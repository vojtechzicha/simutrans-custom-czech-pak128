"""Low platforms of the Czech stations where passengers walk over the tracks (group Stations): platform 1 along
the station house, the island and the outer platform, and the paths of a stabling yard. The narrow platforms
(gen_platforms.py) lie only between two tracks; these are the pieces round them (owner, 2026-12-22).

After the photographs of March 2025 at vlakemjednoduse.cz (Chlumec nad Cidlinou, Velký Osek) and Wikimedia Commons
"Praha jih (odstavné nádraží)":
- platform 1 is wide, tiled, with a light block edge, under the lean-to canopy of the house;
- the island of Chlumec is a strip of big concrete slabs along each edge with gravel and grass between them and lamp
  posts striped yellow and black;
- in the yard a flat grey path runs between the tracks, along it a line of concrete cable covers, grey power stands
  with yellow posts, light masts, and panel crossings for the staff.

The crossing is drawn by gen_platforms.py (the `band` of a model, see gen_stops.layer_images), so it continues the one
of the narrow platforms to the pixel. Three pieces: "front" crosses the track and ramps up onto the platform (platform 1,
an outer platform), "through" crosses the track and the platform (an island with more tracks behind it), "end" comes
from the platform's back and stops there (the far half of the last island).
"""
from __future__ import annotations

import numpy as np

import gen_platforms as gp
from core import Solid, TW, ZW, sd_box, sd_capsule, sd_cyl_z, sd_profile
from metro import ends, hexrgb, noisy, side
from rail import EDGE, LED, PLAT_Z, SIGN_BLUE, SODIUM, every, name_board
from regular import SHELTERS

C_EDGE = 0.5 - EDGE
Z = 1.7                     # 3 px in the game, the height of the narrow platforms
B0, B1 = gp.BAND
DIP = gp.DIP


def smooth(a, c, n, seed):
    """soft noise 0..1 in cells of 1/n tile, periodic along the track, so that it has no seam at the tile edge"""
    x, y = np.asarray(a) * n, np.asarray(c) * n
    i, j = np.floor(x).astype(int), np.floor(y).astype(int)
    f, g = x - i, y - j
    f, g = f * f * (3 - 2 * f), g * g * (3 - 2 * g)

    def h(p, q):
        return gp.hash2(np.mod(p, n), q, seed)
    return (h(i, j) * (1 - f) + h(i + 1, j) * f) * (1 - g) + (h(i, j + 1) * (1 - f) + h(i + 1, j + 1) * f) * g


def mix(out, where, col):
    return np.where(where[:, None], col, out)


# ----------------------------------------------------------------- surfaces: fn(ctx) -> rgb, by a and the distance r from the edge
def gravel(ctx, base=(150, 142, 128), grass=0.0):
    out = noisy(base, ctx, 34)
    if grass:
        g = smooth(ctx.a, ctx.c, 9, 5) * 0.6 + smooth(ctx.a, ctx.c, 23, 6) * 0.4 + (ctx.n2 - 0.5) * 0.16
        out = mix(out, g > 1 - grass, noisy((112, 126, 74), ctx, 26))
    return out


def tiles(ctx, r):
    """square concrete tiles, a light block edge; here and there a darker one"""
    t = gp.hash2(np.floor(ctx.a / 0.05).astype(int), np.floor(ctx.c / 0.05).astype(int), 3)
    out = noisy((158, 155, 148), ctx, 9) + ((t - 0.5) * 20)[:, None]
    out = mix(out, (np.mod(ctx.a, 0.05) < 0.005) | (np.mod(ctx.c, 0.05) < 0.005), np.array((128, 125, 118), float))
    out = mix(out, r < 0.034, noisy((196, 193, 184), ctx, 8))
    return mix(out, (r < 0.034) & (np.mod(ctx.a, 0.1) < 0.006), np.array((146, 142, 134), float))


def asphalt(ctx, r):
    """old asphalt with newer patches, worn stone blocks along the edge, grass at the back"""
    out = noisy((124, 122, 120), ctx, 12)
    out = mix(out, smooth(ctx.a, ctx.c, 5, 8) > 0.66, noisy((104, 103, 103), ctx, 9))
    t = gp.hash2(np.floor(ctx.a / 0.0625).astype(int), 1, 4)
    out = mix(out, r < 0.036, noisy((168, 162, 150), ctx, 12) + ((t - 0.5) * 26)[:, None])
    return mix(out, (r < 0.036) & (np.mod(ctx.a, 0.0625) < 0.007), np.array((104, 100, 92), float))


def paving(ctx, r):
    """light interlocking blocks, the yellow guiding line of the recent rebuilds"""
    row = np.floor(ctx.c / 0.03)
    out = noisy((186, 184, 178), ctx, 8)
    out = mix(out, (np.mod(ctx.a + row % 2 * 0.016, 0.032) < 0.004) | (np.mod(ctx.c, 0.03) < 0.004), np.array((166, 164, 158), float))
    out = mix(out, r < 0.030, noisy((204, 203, 198), ctx, 6))
    return mix(out, (r > 0.052) & (r < 0.062), np.array((228, 188, 62), float))


def slab_strip(width=0.150):
    def mat(ctx, r):
        """big concrete slabs along the edge, gravel and grass behind them (Chlumec nad Cidlinou)"""
        t = gp.hash2(np.floor(ctx.a / 0.125).astype(int), 2, 7)
        slab = noisy((176, 168, 156), ctx, 13) + ((t - 0.5) * 26)[:, None]
        slab = mix(slab, (np.mod(ctx.a, 0.125) < 0.006) | (np.abs(r - width / 2) < 0.0025), np.array((124, 116, 104), float))
        return np.where((r < width)[:, None], slab, gravel(ctx, grass=0.50))
    return mat


def sudop(ctx, r):
    """gravel behind concrete edge blocks"""
    out = mix(gravel(ctx, (152, 143, 128), 0.24), r < 0.040, noisy((178, 177, 170), ctx, 8))
    return mix(out, (r < 0.040) & (np.mod(ctx.a, 0.1) < 0.006), np.array((104, 102, 98), float))


def asphalt_strip(ctx, r):
    """a strip of greenish old asphalt behind a concrete edge, then gravel and grass (Chlumec, the outer platform)"""
    out = np.where((r < 0.150)[:, None], noisy((132, 142, 136), ctx, 12), gravel(ctx, grass=0.62))
    return mix(out, r < 0.032, noisy((190, 187, 178), ctx, 8))


SURFACE = {"tiles": tiles, "asphalt": asphalt, "paving": paving, "slabs": slab_strip(), "gravel": sudop, "strip": asphalt_strip}
BANDS = {"tiles": "beton", "asphalt": "drevo", "paving": "pryz", "slabs": "beton", "gravel": "drevo", "strip": "beton"}
WALL = {"tiles": (184, 180, 170), "asphalt": (150, 142, 128), "paving": (190, 189, 184), "slabs": (164, 156, 142),
        "gravel": (170, 168, 160), "strip": (176, 172, 162)}


# ----------------------------------------------------------------- the slab
def slab(tile, surface, piece=None):
    a0, a1 = ends(tile, gp.END_GAP)
    top = SURFACE[surface]

    def height(a, c):
        p = np.ones(np.shape(a))
        if tile.end_a0:
            p = np.minimum(p, np.clip((a - a0) / gp.END_RAMP, 0, 1))
        if tile.end_a1:
            p = np.minimum(p, np.clip((a1 - a) / gp.END_RAMP, 0, 1))
        if piece:
            d = np.clip(np.maximum(B0 - a, a - B1) / DIP, 0, 1)
            if piece == "front":
                d = np.maximum(d, np.clip((C_EDGE - 0.006 - c) / 0.15, 0, 1))
            elif piece == "end":
                d = np.maximum(d, np.clip(c / 0.20, 0.12, 1))
            p = np.minimum(p, d)
        return np.where(p < 0.02, -2.0, Z * p)

    def fn(p):
        a, c = p[0] / TW, p[1] / TW
        return np.maximum(sd_box(p, (a0, -0.01, -1), (a1, C_EDGE, Z)), (p[2] / ZW - height(a, c)) * ZW * 0.8)

    def mat(ctx):
        out = top(ctx, C_EDGE - ctx.c)
        if piece:                                                    # the walkway up onto the platform
            deep = (ctx.c > C_EDGE - 0.16) if piece == "front" else (ctx.c < 0.21)
            on = (ctx.a > B0) & (ctx.a < B1) & deep & (piece != "through")
            way = noisy((178, 175, 166), ctx, 8)
            way = mix(way, (np.mod(ctx.c, 0.07) < 0.005) | (np.abs(ctx.a - (B0 + B1) / 2) < 0.003), np.array((126, 122, 114), float))
            out = np.where(on[:, None], way, out)
        wall = np.abs(ctx.n[:, 2]) < 0.35
        blocks = mix(noisy(WALL[surface], ctx, 9), np.mod(ctx.a, 0.1) < 0.008, np.array(WALL[surface], float) * 0.66)
        return np.where(wall[:, None], blocks, out)
    return [Solid(fn, mat=mat, part=side(tile))]


# ----------------------------------------------------------------- what stands on it
def lamp(tile, post=(150, 154, 152), kind="cobra", stripes=False, a=0.12, h=16.0):
    a0, a1 = ends(tile, 0.04)
    if not a0 <= a <= a1:
        return []
    sp = side(tile)

    def striped(ctx):
        return np.where((np.mod(ctx.z + ctx.a * 60, 1.7) < 0.85)[:, None], np.array((226, 190, 40), float), np.array((44, 42, 40), float))
    S = [Solid(lambda p: sd_cyl_z(p, a, 0.0, 0.009, 0, h), post, part=sp, snow=False)]
    if stripes:
        S.append(Solid(lambda p: sd_cyl_z(p, a, 0.0, 0.015, 0, Z + 5.4), mat=striped, part=sp, snow=False))
    head, rise = (LED, 0.0) if kind == "led" else (SODIUM, 1.0)
    S.append(Solid(lambda p: sd_capsule(p, (a, 0.0, h - 0.2), (a, 0.09, h + rise), 0.5), post, part=sp, snow=False))
    S.append(Solid(lambda p: sd_box(p, (a - 0.014, 0.05, h + rise - 0.55), (a + 0.014, 0.125, h + rise)), head, part=sp, lit=head))
    S.append(Solid(lambda p: sd_box(p, (a - 0.016, 0.045, h + rise), (a + 0.016, 0.13, h + rise + 0.45)), post, part=sp))
    return S


def bench(tile, seat=(126, 92, 64), a=0.36, c=0.045, bin_col=(96, 100, 104)):
    a0, a1 = ends(tile, 0.04)
    if not (a0 <= a - 0.07 and a + 0.12 <= a1):
        return []
    sp = side(tile)
    return [Solid(lambda p: sd_box(p, (a - 0.07, c - 0.02, Z + 0.9), (a + 0.07, c + 0.025, Z + 1.5)), seat, part=sp),
            Solid(lambda p: sd_box(p, (a - 0.07, c - 0.02, Z + 1.5), (a + 0.07, c - 0.012, Z + 3.0)), seat, part=sp),
            Solid(lambda p: sd_cyl_z(p, a + 0.105, c, 0.012, Z, Z + 2.2), bin_col, part=sp)]


CANOPY = {"black": dict(post=(48, 50, 52), sheet=(110, 104, 98), rim=(58, 58, 58), lamp=SODIUM),     # Velký Osek
          "grey": dict(post=(120, 126, 130), sheet=(148, 152, 154), rim=(96, 104, 110), lamp=LED)}  # Chlumec nad Cidlinou


def canopy(tile, look):
    """The lean-to roof of the station house: highest at the wall, a deep rim over a row of thin posts with brackets, the
    name board on the rim"""
    o, sp = CANOPY[look], side(tile)
    a0, a1 = ends(tile, 0.03)
    zt, c1 = 13.4, 0.300

    def rz(c):
        return zt + 3.6 * np.clip(1 - c / c1, 0, 1)

    def sheet(ctx):
        out = noisy(o["sheet"], ctx, 8)
        out = np.where((np.mod(ctx.a, 0.0625) < 0.007)[:, None], out - 20, out)
        return np.where((ctx.c > c1 - 0.012)[:, None], np.array(o["rim"], float), out)

    def board(ctx):
        on = (np.abs(ctx.z - zt - 0.3) < 0.55) & (np.abs(ctx.a - 0.5) < 0.115) & (np.mod(ctx.a, 0.020) < 0.0135)
        return np.where(on[:, None], np.array((242, 242, 242), float), np.array(SIGN_BLUE, float))
    S = [Solid(lambda p: sd_profile(p, a0, a1, -0.01, c1, rz, 0.7), mat=sheet, part=sp),
         Solid(lambda p: sd_box(p, (a0, c1 - 0.012, zt - 1.3), (a1, c1, zt + 0.2)), o["rim"], part=sp, snow=False)]
    for a in every(tile, 1 / 3, offset=1 / 6):
        S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, c1 - 0.030, 0.008, 0, zt), o["post"], part=sp, snow=False))
        for d in (-0.045, 0.045):
            S.append(Solid(lambda p, a=a, d=d: sd_capsule(p, (a, c1 - 0.030, zt - 3.0), (a + d, c1 - 0.030, zt - 0.8), 0.32), o["post"], part=sp, snow=False))
    if not (tile.end_a0 or tile.end_a1):
        S.append(Solid(lambda p: sd_box(p, (0.37, c1 - 0.002, zt - 1.0), (0.63, c1 + 0.006, zt + 1.6)), mat=board, part=sp, snow=False))
    return S


def shelter(name):
    return lambda tile: SHELTERS[name](tile, Z)


# ----------------------------------------------------------------- the platforms
def platform(surface, piece=None, roof=None, hut=None, seats=False, stripes=False, kind="cobra", seat=(126, 92, 64), post=(150, 154, 152)):
    def model(tile):
        S = slab(tile, surface, piece)
        if roof:
            S += canopy(tile, roof)
        elif not (seats or hut):
            S += lamp(tile, post, kind, stripes)
        if hut and not piece:
            return S + shelter(hut)(tile)
        if not piece:
            if seats or roof:                       # lamp tiles and bench tiles alternate along the platform
                S += bench(tile, seat)
            if not roof and (tile.end_a0 or tile.end_a1):
                S += name_board(tile, a=0.66)
        return S
    model.island = True
    if piece in ("front", "through"):
        model.band = BANDS[surface]
    if roof:
        model.rooflights = {}
    return model


# ----------------------------------------------------------------- the stabling yard
def yard(look, thing=None, crossing=False):
    """Flat paths on both sides of the track, half of each, so that two neighbouring tracks share a whole one whatever the
    side the engine gives them. things stand on the platform side, in the middle of the path"""
    new = look == "new"

    def path(ctx):
        out = noisy((136, 138, 138) if new else (124, 116, 106), ctx, 14 if new else 30)
        if not new:
            g = smooth(ctx.a, ctx.c, 8, 15) * 0.55 + smooth(ctx.a, ctx.c, 21, 16) * 0.45 + (ctx.n2 - 0.5) * 0.2
            out = mix(out, g > 0.60, noisy((108, 122, 70), ctx, 28))
        cover = (ctx.c < 0.022)
        cov = mix(noisy((196, 194, 188) if new else (160, 156, 146), ctx, 10), np.mod(ctx.a, 0.05) < 0.006, np.array((128, 126, 120), float))
        out = np.where(cover[:, None], cov, out)
        if new:
            out = mix(out, np.abs(ctx.c - 0.262) < 0.004, np.array((186, 186, 182), float))
        return out

    def model(tile):
        a0, a1 = ends(tile, 0.02)
        S = []
        for m in (False, True):
            s = Solid(lambda p: sd_box(p, (a0, -0.01, -1), (a1, 0.27 if new else 0.25, 0.22)), mat=path, part="back", mirror=m)
            s.ground = True
            S.append(s)
        sp = side(tile)

        def put(lo, hi, col, **k):
            if a0 <= lo[0] and hi[0] <= a1:
                S.append(Solid(lambda p: sd_box(p, lo, hi), col, part=sp, snow=k.pop("snow", False), **k))
        if thing == "power":                       # preheating stand: a grey cabinet on a block, its cable, a yellow post each side
            put((0.26, 0.050, 0), (0.34, 0.105, 1.0), (170, 168, 160))
            put((0.27, 0.056, 1.0), (0.33, 0.100, 6.0), (150, 160, 164), snow=True)
            put((0.27, 0.100, 3.0), (0.33, 0.103, 4.2), (232, 196, 44))
            for a in (0.225, 0.375):
                S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.078, 0.009, 0, 4.0), (232, 196, 44), part=sp, snow=False))
            S.append(Solid(lambda p: sd_capsule(p, (0.33, 0.09, 3.6), (0.385, 0.13, 0.6), 0.35), (40, 40, 42), part=sp, snow=False))
            put((0.74, 0.060, 0), (0.77, 0.085, 3.4), (62, 104, 168))                                   # water hydrant
        elif thing == "mast":                      # a lattice light mast with a crown of floodlights
            h = 31.0

            def lattice(ctx):
                k = np.mod(ctx.z * 0.55 + ctx.a * 40, 2.0) < 1.0
                return np.where(k[:, None], np.array((156, 162, 164), float), np.array((104, 110, 114), float))
            S.append(Solid(lambda p: sd_box(p, (0.47, 0.030, 0), (0.53, 0.085, 1.6)), (172, 170, 162), part=sp))
            S.append(Solid(lambda p: sd_box(p, (0.488, 0.046, 1.6), (0.512, 0.068, h)), mat=lattice, part=sp, snow=False))
            S.append(Solid(lambda p: sd_box(p, (0.44, 0.040, h - 1.0), (0.56, 0.074, h)), (118, 124, 128), part=sp))
            for a in (0.452, 0.484, 0.516, 0.548):
                S.append(Solid(lambda p, a=a: sd_box(p, (a - 0.011, 0.070, h - 2.3), (a + 0.011, 0.090, h - 1.0)), LED if new else SODIUM, part=sp, lit=LED if new else SODIUM))
        elif thing == "deck":                      # the cleaners' walkway: grating on legs, a yellow handrail
            put((a0 + 0.02, 0.030, 3.6), (a1 - 0.02, 0.110, 4.2), (142, 148, 150), snow=True)
            for a in every(tile, 1 / 4, offset=1 / 8):
                for c in (0.036, 0.104):
                    S.append(Solid(lambda p, a=a, c=c: sd_cyl_z(p, a, c, 0.006, 0, 3.6), (104, 110, 112), part=sp, snow=False))
                S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.034, 0.005, 4.2, 8.2), (226, 190, 44), part=sp, snow=False))
            for z in (6.2, 8.2):
                S.append(Solid(lambda p, z=z: sd_box(p, (a0 + 0.02, 0.030, z - 0.22), (a1 - 0.02, 0.038, z + 0.22)), (226, 190, 44), part=sp, snow=False))
        return S
    if crossing:
        model.band = "beton"
        model.band_over = True                     # the panels lie on the path
    return model


MODELS = {}
for _s in ("tiles", "asphalt", "paving"):
    _k = dict(kind="led" if _s == "paving" else "cobra", seat=(92, 98, 104) if _s == "paving" else (126, 92, 64))
    MODELS[f"low_house_{_s}"] = platform(_s, **_k)
    MODELS[f"low_house_{_s}_bench"] = platform(_s, seats=True, **_k)
    MODELS[f"low_house_{_s}_crossing"] = platform(_s, "front", **_k)
    for _r in CANOPY:
        MODELS[f"low_house_{_s}_{_r}"] = platform(_s, roof=_r, **_k)
        MODELS[f"low_house_{_s}_{_r}_crossing"] = platform(_s, "front", roof=_r, **_k)
for _s in ("slabs", "gravel", "paving", "strip"):
    _k = dict(stripes=_s in ("slabs", "strip"), kind="led" if _s == "paving" else "cobra")
    MODELS[f"low_island_{_s}"] = platform(_s, **_k)
    MODELS[f"low_island_{_s}_bench"] = platform(_s, seats=True, **_k)
    for _p in ("front", "through", "end"):
        MODELS[f"low_island_{_s}_{_p}"] = platform(_s, _p, **_k)
    for _h in ("precast_grey", "precast_light", "boards", "masonry", "glass_blue"):
        MODELS[f"low_island_{_s}_{_h}"] = platform(_s, hut=_h, **_k)
for _l in ("new", "old"):
    MODELS[f"yard_{_l}"] = yard(_l)
    MODELS[f"yard_{_l}_crossing"] = yard(_l, crossing=True)
    for _t in ("power", "mast", "deck"):
        MODELS[f"yard_{_l}_{_t}"] = yard(_l, _t)

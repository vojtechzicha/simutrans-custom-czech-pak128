"""Platforms and bus stations of the Středočeský kraj (group StationsSTC): the canopies of
Kolín, Kutná Hora, Nymburk, Lysá nad Labem, Poděbrady, Český Brod, Říčany, Čelákovice,
Beroun and Kralupy nad Vltavou, each with its uncovered platform, and the bus stations of
Kolín, Příbram, Mělník, Beroun, Benešov and Slaný.

Same frames and rules as rail.py and brno.py: a model is written for the platform on the far
side (small c), canopies end over the platform, heights are real at 4 px/m and the yaml's
stretch makes them taller. What stands under a roof is seen from the front only up to about
two fifths of the column's height, so balustrades and benches carry a station's colour as much
as the roof does.

After the photographs of vlakemjednoduse.cz (month and year in the docstrings) and, for the
Příbram bus station, of archiweb.cz, looked at on 2026-12-22. The stations are the busiest ones
of the kraj in the PID timetable of that month that have a look of their own.
"""
from __future__ import annotations

import numpy as np

import bus
from brno import B_EDGE, BPZ, v_canopy
from core import Solid, sd_box, sd_capsule, sd_cyl_z, sd_profile
from metro import ends, hexrgb, noisy, side
from rail import CAN_C, PLAT_Z, SODIUM, benches, every, open_platform, platform, stairs

WOOD = (142, 96, 64)
SLATS = (52, 56, 60)


def with_kit(canopy, *kit):
    """a canopy with the furniture that belongs to it: each of `kit` is a function of the tile"""
    def model(tile):
        S = canopy(tile)
        for k in kit:
            S += k(tile)
        return S
    model.island = True
    model.rooflights = {}
    return model


def gable_band(color, z0, rise, h=2.4, below=0.9):
    """a V canopy's end face in the edge colour, as the name board's background"""
    def kit(tile):
        sp = side(tile)
        a0, a1 = ends(tile, 0.04)
        S = []
        for flag, x0, x1 in ((tile.end_a0, a0, a0 + 0.012), (tile.end_a1, a1 - 0.012, a1)):
            if flag:
                S.append(Solid(lambda p, x0=x0, x1=x1: sd_profile(p, x0, x1, -0.01, CAN_C,
                                                                  lambda c: z0 - below + rise * np.clip(c / CAN_C, 0, 1), h), color, part=sp))
        return S
    return kit


def posts(color, w=0.017, c=(0.036, 0.070), step=1 / 3):
    """broad columns drawn a little in front of the middle of the island, where the game still
    sees them under the roof"""
    def kit(tile):
        return [Solid(lambda p, ar=ar: sd_box(p, (ar - w, c[0], PLAT_Z), (ar + w, c[1], 13.4)), color, part=side(tile))
                for ar in every(tile, step, step / 2)]
    return kit


# ----------------------------------------------------------------- Kolín
KOL_BASE, KOL_RED = (170, 166, 160), hexrgb(0x7A2E27)
kolin = with_kit(
    v_canopy(KOL_RED, KOL_RED, (104, 90, 82), (126, 120, 114), KOL_BASE, line=(222, 200, 110), riveted=True),
    lambda t: stairs(t, None, KOL_RED, a=(0.34, 0.66), z1=5.8, step=0.04, wall=(196, 192, 184), wall_z=2.9),
    lambda t: benches(t, (124, 82, 58), SLATS, at=(0.15, 0.85)))
kolin.__doc__ = """Kolín: riveted V roofs, everything in dark red: columns with curved brackets, arms, purlins
and the balustrades of the stairs (photos of June 2020)"""
kolin_open = open_platform(base=KOL_BASE, line=(222, 200, 110), post=(160, 164, 166), kind="cobra", head=SODIUM, bench=(124, 82, 58))

# ----------------------------------------------------------------- Kutná Hora
KH_BASE, KH_BLUE = (164, 158, 150), hexrgb(0x2350A8)
kutna_hora = with_kit(
    v_canopy(KH_BLUE, (74, 74, 76), (84, 82, 80), (112, 108, 104), KH_BASE, tactile=False),
    posts(KH_BLUE, 0.024),
    lambda t: stairs(t, None, (112, 74, 56), a=(0.36, 0.64), z1=5.0, cw=0.12, step=1.0, wall=(228, 226, 218), wall_z=4.7),
    lambda t: benches(t, (96, 78, 62), SLATS, at=(0.05, 0.95), w=0.04))
kutna_hora.__doc__ = """Kutná Hora hl.n.: dark V roofs on broad bright blue columns over old asphalt, white
parapets with a brown cap round the stairs (photos of May 2024)"""
kutna_hora_open = open_platform(base=KH_BASE, tactile=False, post=(196, 196, 190), kind="mushroom", head=SODIUM)

# ----------------------------------------------------------------- Nymburk
NYM_BASE, NYM_BLUE = (190, 184, 170), hexrgb(0x2A4C9E)
nymburk = with_kit(
    v_canopy(NYM_BLUE, NYM_BLUE, (216, 218, 214), (184, 186, 184), NYM_BASE, twin=True),
    lambda t: stairs(t, None, (150, 170, 112), a=(0.34, 0.66), z1=5.0, step=1.0, wall=(196, 186, 176), wall_z=4.7),
    lambda t: benches(t, (122, 84, 62), SLATS, at=(0.13, 0.87)))
nymburk.__doc__ = """Nymburk hl.n.: blue twin columns and blue edges under light sheet, low parapets with the
green tiles of the 1980s, brown benches on pale concrete (photos of March 2025)"""
nymburk_open = open_platform(base=NYM_BASE, post=(150, 156, 160), kind="cobra", head=SODIUM, bench=(122, 84, 62))

# ----------------------------------------------------------------- Beroun
BER_BASE, BER_BLUE = (176, 172, 166), hexrgb(0x1F4DB8)
beroun = with_kit(
    v_canopy(BER_BLUE, BER_BLUE, (220, 224, 226), (178, 184, 190), BER_BASE, line=(238, 206, 40)),
    gable_band(BER_BLUE, 12.6, 3.4),
    lambda t: stairs(t, None, BER_BLUE, a=(0.33, 0.67), z1=6.0, step=0.03, wall=(206, 204, 198), wall_z=2.9))
beroun.__doc__ = """Beroun: bright blue V roofs on one row of blue columns, blue gables behind the name
boards and blue railings, a strong yellow line (photos of August 2020)"""
beroun_open = open_platform(base=BER_BASE, line=(238, 206, 40), post=(176, 180, 184), bench=BER_BLUE)

# ----------------------------------------------------------------- Kralupy nad Vltavou
KRA_BASE, KRA_BLUE = (186, 170, 146), hexrgb(0x2C5796)
kralupy = with_kit(
    v_canopy(KRA_BLUE, (92, 88, 82), (112, 106, 98), (136, 130, 122), KRA_BASE, tactile=False, fascia=(150, 146, 138)),
    posts(KRA_BLUE),
    lambda t: stairs(t, None, (222, 212, 192), a=(0.36, 0.64), z1=5.2, cw=0.12, step=1.0, wall=(212, 200, 176), wall_z=4.9),
    lambda t: benches(t, (104, 108, 110), SLATS, at=(0.06, 0.94), w=0.045))
kralupy.__doc__ = """Kralupy nad Vltavou: dark ribbed sheet on blue columns, massive parapets faced with
marble round the stairs, brownish worn concrete (photos of September 2024)"""
kralupy_open = open_platform(base=KRA_BASE, tactile=False, post=(196, 196, 190), kind="mushroom", head=SODIUM, bench=(104, 108, 110))

# ----------------------------------------------------------------- Český Brod
CB_BASE, CB_BLUE = (190, 184, 168), hexrgb(0x1D5A9E)
cesky_brod = with_kit(
    v_canopy(CB_BLUE, CB_BLUE, (150, 152, 152), (138, 142, 146), CB_BASE, line=(230, 200, 70), fascia=(96, 102, 110)),
    lambda t: stairs(t, None, (52, 124, 196), a=(0.34, 0.66), z1=6.0, step=0.03, wall=(222, 222, 216), wall_z=2.9),
    lambda t: benches(t, (40, 96, 176), (40, 96, 176), at=(0.10, 0.22, 0.78, 0.90), w=0.045))
cesky_brod.__doc__ = """Český Brod: blue columns under grey roofs with a dark edge, rows of blue seats and light
blue railings (photos of August 2024)"""
cesky_brod_open = open_platform(base=CB_BASE, line=(230, 200, 70), post=(170, 174, 176), bench=(40, 96, 176))


# ----------------------------------------------------------------- Lysá nad Labem
LYS_BASE, LYS_GREY = (186, 174, 154), (142, 146, 148)


def lysa(tile):
    """Lysá nad Labem: V roofs of cream translucent sheet on an open lattice of grey steel, tall
    round grey columns, yellow glass in grey frames round the stairs (photos of September 2023)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile, base=LYS_BASE, tactile=False)]

    def vz(c):
        return 14.0 + 3.2 * np.clip(c / CAN_C, 0, 1)

    def sheet(ctx):
        out = noisy((236, 226, 196), ctx, 6)
        return np.where((np.mod(ctx.a, 0.028) < 0.010)[:, None], out - 16, out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, vz, 0.6), mat=sheet, part=sp, glass=0.22, snow=True))
    for cc in (0.004, 0.105, 0.205, CAN_C - 0.006):
        S.append(Solid(lambda p, cc=cc: sd_box(p, (a0, cc - 0.006, float(vz(cc)) - 1.2), (a1, cc + 0.006, float(vz(cc)) + 0.9)), LYS_GREY,
                       part=sp))
    for k, ar in enumerate(every(tile, 1 / 8)):          # zigzag lattice under the sheet
        for d in (1, -1):
            nx = ar + d / 16
            if a0 - 1e-6 <= nx <= a1 + 1e-6:
                S.append(Solid(lambda p, ar=ar, nx=nx: sd_capsule(p, (ar, 0.0, 13.2), (nx, CAN_C - 0.01, 16.4), 0.35), LYS_GREY, part=sp,
                               snow=False))
    S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.010, 15.6), (a1, CAN_C, 18.4)), LYS_GREY, part=sp))
    for ar in every(tile, 1 / 3, 1 / 6):
        S.append(Solid(lambda p, ar=ar: sd_cyl_z(p, ar, 0.0, 0.014, PLAT_Z, 14.0), LYS_GREY, part=sp))
    return S + stairs(tile, (232, 208, 136), LYS_GREY, a=(0.36, 0.64), z1=6.4, step=0.056) + benches(tile, (110, 80, 62), SLATS, at=(0.09, 0.91))


lysa_open = open_platform(base=LYS_BASE, tactile=False, post=(214, 216, 214), kind="mushroom", head=SODIUM, bench=(110, 80, 62))

# ----------------------------------------------------------------- Poděbrady
POD_BASE, POD_GREEN = (190, 172, 148), hexrgb(0x3C6650)


def podebrady(tile):
    """Poděbrady: V roofs with a cream edge on a green lattice frame and slim green columns; red
    brick parapets with green rails round the stairs, a yellow line (photos of March 2025)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = v_canopy(POD_GREEN, POD_GREEN, (170, 172, 160), (196, 190, 174), POD_BASE, line=(232, 206, 60), fascia=(236, 226, 200))(tile)
    for ar in every(tile, 1 / 6, 1 / 6):
        for d in (1, -1):
            nx = ar + d / 12
            if a0 - 1e-6 <= nx <= a1 + 1e-6:
                S.append(Solid(lambda p, ar=ar, nx=nx: sd_capsule(p, (ar, CAN_C - 0.02, 13.0), (nx, CAN_C - 0.02, 15.4), 0.35), POD_GREEN,
                               part=sp, snow=False))
    S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.026, 12.6), (a1, CAN_C - 0.014, 13.4)), POD_GREEN, part=sp))
    st = stairs(tile, None, POD_GREEN, a=(0.31, 0.69), z1=6.2, step=0.095, wall=(178, 78, 56), wall_z=4.8)

    def bricks(ctx):
        out = noisy((178, 78, 56), ctx, 12)
        row = np.floor(ctx.z / 0.8)
        j = (np.mod(ctx.z, 0.8) < 0.18) | (np.mod(ctx.a + (row % 2) * 0.012, 0.024) < 0.003)
        return np.where(j[:, None], np.array((206, 150, 128), float), out)
    for q in st[1:2]:
        q.mat = bricks
    return S + st + benches(tile, (136, 84, 56), SLATS, at=(0.13, 0.87))


podebrady.island = True
podebrady.rooflights = {"glass": 0.8}
lysa.island = True
lysa.rooflights = {"glass": 0.85}
podebrady_open = open_platform(base=POD_BASE, line=(232, 206, 60), post=POD_GREEN, kind="cobra", head=SODIUM, bench=(136, 84, 56))

# ----------------------------------------------------------------- Říčany
RIC_BASE, RIC_DARK = (178, 176, 170), hexrgb(0x343B44)


def _graffiti(colors):
    def mat(ctx):
        w = np.sin(ctx.a * 61.0 + ctx.z * 0.9) + np.sin(ctx.a * 23.0 - ctx.z * 1.7 + 1.3)
        out = np.broadcast_to(np.array(colors[0], float), (ctx.z.size, 3)).copy()
        out = np.where((w > 0.45)[:, None], np.array(colors[1], float), out)
        out = np.where((w < -0.55)[:, None], np.array(colors[2], float), out)
        return np.where((np.abs(w) < 0.10)[:, None], np.array(colors[3], float), out)
    return mat


def ricany(tile):
    """Říčany: light sheet bent up like open wings over anthracite steel on two rows of dark
    columns; the parapets round the stairs are painted with graffiti in yellow, orange and green
    (photos of March 2023)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile, base=RIC_BASE, line=(226, 214, 140))]

    def vz(c):
        t = np.clip(c / CAN_C, 0, 1)
        return 13.6 + 3.6 * t ** 0.6

    def sheet(ctx):
        up = ctx.n[:, 2] > 0.3
        out = np.where(up[:, None], noisy((190, 194, 196), ctx, 5), noisy((120, 126, 132), ctx, 5))
        return np.where((np.mod(ctx.a, 0.028) < 0.011)[:, None], out - 13, out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, vz, 0.8), mat=sheet, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.010, 16.2), (a1, CAN_C, 18.4)), RIC_DARK, part=sp))
    for ar in every(tile, 1 / 4, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.010, 0.115, PLAT_Z), (ar + 0.010, 0.135, 15.0)), RIC_DARK, part=sp))
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.006, ar + 0.006, -0.01, CAN_C, lambda c: vz(c) - 1.1, 1.1), RIC_DARK, part=sp))
    st = stairs(tile, None, RIC_DARK, a=(0.31, 0.69), z1=6.2, step=0.19, wall=(232, 184, 40), wall_z=5.2)
    for q in st[1:2]:
        q.mat = _graffiti(((236, 188, 36), (220, 92, 34), (86, 158, 70), (250, 240, 200)))
    return S + st


ricany.island = True
ricany.rooflights = {}
ricany_open = open_platform(base=RIC_BASE, line=(226, 214, 140), post=(150, 156, 160), kind="cobra", head=SODIUM, bench=(96, 102, 108))

# ----------------------------------------------------------------- Čelákovice
CEL_BASE, CEL_RED, CEL_OLIVE = (182, 176, 164), hexrgb(0xA32A34), hexrgb(0x9AA24A)


def celakovice(tile):
    """Čelákovice (2017-18): greenish glass rising outwards on dark beams, columns in turn dark
    and dark red, red railings round the stairs, olive green edges like those of the canopy at
    the station building (photos of March 2026)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    dark, glass = hexrgb(0x33393C), (150, 196, 176)
    S = [platform(tile, base=CEL_BASE, line=(230, 204, 84))]

    def vz(c):
        return 13.6 + 3.0 * np.clip(c / CAN_C, 0, 1)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, vz, 0.5), glass, part=sp, glass=0.3, snow=False))
    for ar in every(tile, 1 / 12):
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.004, ar + 0.004, -0.01, CAN_C, lambda c: vz(c) - 0.3, 1.0), dark, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.014, 15.2), (a1, CAN_C, 17.8)), CEL_OLIVE, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, -0.01, 12.8), (a1, 0.022, 14.6)), CEL_OLIVE, part=sp))
    for k in range(4):
        ar = (k + 0.5) / 4
        if a0 <= ar <= a1:
            col = CEL_RED if k % 2 else dark
            S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.012, 0.105, PLAT_Z), (ar + 0.012, 0.129, 14.2)), col, part=sp))
            S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.007, ar + 0.007, 0.0, CAN_C, lambda c: vz(c) - 1.4, 1.4), dark, part=sp))
    return S + stairs(tile, None, CEL_RED, a=(0.30, 0.70), z1=6.2, step=0.033, wall=(206, 202, 192), wall_z=2.9) \
        + benches(tile, (128, 88, 62), (210, 212, 208), at=(0.11, 0.89))


celakovice.island = True
celakovice.rooflights = {"glass": 0.8}
celakovice_open = open_platform(base=CEL_BASE, line=(230, 204, 84), post=(176, 180, 182), bench=(128, 88, 62))


# ----------------------------------------------------------------- bus stations
def _edge(tile, a_at=0.2):
    a0, a1 = ends(tile, 0.02)
    return a0 <= a_at <= a1


def kolin_bus(tile):
    """Kolín (2013-14): the great roof before the station, a thick lens of concrete-grey sheet
    with a sharp light edge, floating on scattered slim silver columns; grey stone paving, silver
    railings, the stand number in white on the columns (photos of February 2024)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.0)
    silver = (178, 182, 184)
    S = [bus.platform(tile, (142, 140, 138), joints=0.045), bus.stop_marking(tile, (222, 222, 216))]

    def rz(c):
        return 15.6 + 1.6 * (np.clip(c / B_EDGE, 0, 1)) ** 2

    def shell(ctx):
        up = ctx.n[:, 2] > 0.3
        out = np.where(up[:, None], noisy((150, 150, 148), ctx, 6), noisy((130, 124, 116), ctx, 6))
        return np.where((up & (ctx.c > B_EDGE - 0.020))[:, None], np.array((216, 218, 216), float), out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.0, B_EDGE, rz, 1.5), mat=shell, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, B_EDGE - 0.006, 17.0), (a1, B_EDGE, 18.6)), (214, 216, 214), part=sp))
    for ar, cc in ((0.10, 0.046), (0.38, 0.104), (0.62, 0.040), (0.86, 0.098)):
        if a0 <= ar <= a1:
            S.append(Solid(lambda p, ar=ar, cc=cc: sd_cyl_z(p, ar, cc, 0.011, BPZ, 16.4), silver, part=sp))
    for z in (4.6, 6.0):
        S.append(Solid(lambda p, z=z: sd_box(p, (max(a0, 0.42), 0.008, z - 0.25), (min(a1, 0.98), 0.014, z + 0.25)), silver, part=sp, snow=False))
    for ar in bus.every(tile, 1 / 8):
        if ar >= 0.42:
            S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.004, 0.006, BPZ), (ar + 0.004, 0.016, 6.2)), silver, part=sp, snow=False))
    return S + bus.signs(tile)


def pribram_bus(tile):
    """Příbram (2009): a long thin dark roof with a deep edge of pale perforated metal on pairs of
    slim grey columns, tall lit timetable cases between them, timber benches (photos of archiweb.cz,
    Autobusové nádraží Příbram)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.0)
    grey, mesh = (112, 118, 124), (206, 210, 212)
    S = [bus.platform(tile, (176, 172, 166), joints=0.03), bus.stop_marking(tile, (222, 222, 216))]

    def roof(ctx):
        up = ctx.n[:, 2] > 0.7
        return np.where(up[:, None], noisy((104, 106, 108), ctx, 6), noisy((74, 78, 82), ctx, 4))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.0, 14.0), (a1, B_EDGE, 15.2)), mat=roof, part=sp))

    def perforated(ctx):
        out = noisy(mesh, ctx, 5)
        dots = (np.mod(ctx.a, 0.014) < 0.006) & (np.mod(ctx.z, 0.9) < 0.45)
        out = np.where(dots[:, None], out - 34, out)
        return np.where((np.mod(ctx.a, 1 / 6) < 0.007)[:, None], np.array((150, 156, 160), float), out)
    S.append(Solid(lambda p: sd_box(p, (a0, B_EDGE - 0.010, 14.0), (a1, B_EDGE, 17.4)), mat=perforated, part=sp))
    if tile.near:
        S.append(Solid(lambda p: sd_box(p, (a0, -0.004, 14.0), (a1, 0.008, 17.4)), mat=perforated, part=sp))
    for ar in bus.every(tile, 1 / 3, 1 / 6):
        for da in (-0.018, 0.018):
            S.append(Solid(lambda p, ar=ar, da=da: sd_box(p, (ar + da - 0.007, 0.070, BPZ), (ar + da + 0.007, 0.088, 14.0)), grey, part=sp))
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.05, 0.072, 12.6), (ar + 0.05, 0.086, 13.8)), mesh, part=sp, snow=False))
    for ar in bus.every(tile, 1 / 3, 1 / 3):
        if not a0 + 0.03 <= ar <= a1 - 0.03:
            continue

        def case(ctx, ar=ar):
            paper = (np.abs(ctx.a - ar) < 0.018) & (ctx.z > 4.4) & (ctx.z < 10.6)
            return np.where(paper[:, None], np.array((236, 236, 230), float), np.array((70, 76, 82), float))
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.024, 0.074, BPZ), (ar + 0.024, 0.086, 11.4)), mat=case, part=sp, snow=False))
    return S + bus.signs(tile)


def melnik_bus(tile):
    """Mělník: flat dark roofs with a thin edge on one row of dark grey square columns, reddish
    paving with a pale guiding strip, black benches (photos of March 2025)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.0)
    dark = (74, 80, 88)
    S = [bus.platform(tile, (178, 142, 124), (206, 198, 184), joints=0.03, band_w=0.014), bus.stop_marking(tile, (222, 222, 216))]

    def roof(ctx):
        up = ctx.n[:, 2] > 0.7
        out = np.where(up[:, None], noisy((108, 112, 116), ctx, 6), noisy(dark, ctx, 4))
        return np.where((up & (np.mod(ctx.a, 0.05) < 0.006))[:, None], out - 16, out)
    S.append(Solid(lambda p: sd_box(p, (a0, 0.0, 13.4), (a1, B_EDGE, 14.6)), mat=roof, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, B_EDGE - 0.008, 12.8), (a1, B_EDGE, 15.4)), (58, 78, 112), part=sp))
    if tile.near:
        S.append(Solid(lambda p: sd_box(p, (a0, -0.004, 12.8), (a1, 0.006, 15.4)), (58, 78, 112), part=sp))
    for ar in bus.every(tile, 1 / 3, 1 / 6):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.014, 0.060, BPZ), (ar + 0.014, 0.086, 13.4)), dark, part=sp))
    return S + bus.signs(tile)[:2] + bus.furniture(tile, bench=(44, 48, 52))


def beroun_bus(tile):
    """Beroun: long glazed shelters in white steel frames with a sloping roof of clear sheet, a
    red strip along the kerb, the white stop pillar with its blue number (photos of August 2020)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.03)
    white, glass = (236, 238, 238), (190, 212, 212)
    S = [bus.platform(tile, (190, 178, 158), (190, 84, 66), joints=0.025, band_w=0.016), bus.stop_marking(tile)]

    def rz(c):
        return 13.4 - 2.2 * np.clip((c - 0.012) / (B_EDGE - 0.02), 0, 1)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.012, B_EDGE - 0.008, rz, 0.5), (206, 220, 220), part=sp, glass=0.45, snow=False))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.012, BPZ + 0.8), (a1, 0.018, 13.0)), glass, part=sp, glass=0.55, snow=False))
    for z in (5.4, 9.0):
        S.append(Solid(lambda p, z=z: sd_box(p, (a0, 0.010, z - 0.4), (a1, 0.020, z + 0.4)), white, part=sp, glass=0.1, snow=False))
    for ar in bus.every(tile, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.005, 0.008, BPZ), (ar + 0.005, 0.022, 13.6)), white, part=sp, snow=False))
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.004, ar + 0.004, 0.012, B_EDGE - 0.008, lambda c: rz(c) - 0.4, 1.1), white, part=sp))
    for cc, zz in ((0.014, 13.4), (B_EDGE - 0.012, 11.2)):
        S.append(Solid(lambda p, cc=cc, zz=zz: sd_box(p, (a0, cc - 0.006, zz - 0.8), (a1, cc + 0.006, zz + 0.7)), white, part=sp))
    if a0 <= 0.2 <= a1:
        def pillar(ctx):
            z = ctx.z
            out = np.broadcast_to(np.array((240, 240, 238), float), (z.size, 3)).copy()
            panel = (z > 5.2) & (z < 10.2) & (np.abs(ctx.a - 0.2) < 0.018)
            out = np.where(panel[:, None], np.array((186, 192, 194), float), out)
            head = (z > 11.2) & (z < 13.4)
            out = np.where(head[:, None], np.array((44, 56, 132), float), out)
            return np.where((head & (np.abs(ctx.a - 0.2) < 0.006) & (np.abs(z - 12.3) < 0.7))[:, None], np.array((240, 240, 240), float), out)
        q = Solid(lambda p: sd_box(p, (0.172, bus.SIGN_C - 0.010, 0), (0.228, bus.SIGN_C + 0.010, 13.6)), mat=pillar, part=sp, snow=False)
        q.nocut = True
        S.append(q)
    return S + bus.furniture(tile, bench=(196, 198, 198))


def benesov_bus(tile):
    """Benešov, the terminal of 2020-21: one huge rust-red roof that rises towards the buses, clad
    in panels whose perforation thickens towards the edge, on massive leaning pillars of the same
    metal; granite setts, black number boards, a white guiding strip (photos 2024-08-01 Benešov,
    autobusové nádraží (1) to (4))"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.0)
    rust, hole = (150, 62, 48), (226, 176, 150)
    S = [bus.platform(tile, (158, 154, 148), (214, 210, 200), joints=0.018, band_w=0.012), bus.stop_marking(tile)]

    def rz(c):
        return 13.0 + 4.4 * np.clip(c / B_EDGE, 0, 1)

    def panels(ctx):
        up = ctx.n[:, 2] > 0.3
        out = np.where(up[:, None], noisy((142, 66, 54), ctx, 8), noisy(rust, ctx, 7))
        seam = (np.mod(ctx.a, 1 / 6) < 0.005) | (np.abs(ctx.c - 0.07) < 0.002)
        out = np.where(seam[:, None], out - 26, out)
        dots = up & (np.mod(ctx.a, 0.022) < 0.009) & (np.mod(ctx.c + 0.4 * (np.floor(ctx.a / 0.022) % 2) * 0.022, 0.022) < 0.009) & (ctx.c > 0.075)
        return np.where(dots[:, None], np.array(hole, float), out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.0, B_EDGE, rz, 1.4), mat=panels, part=sp))
    edge = lambda ctx: np.where(((np.mod(ctx.a, 0.022) < 0.009) & (np.abs(ctx.z - 18.0) < 0.5))[:, None], np.array(hole, float), noisy(rust, ctx, 7))
    S.append(Solid(lambda p: sd_box(p, (a0, B_EDGE - 0.010, 16.4), (a1, B_EDGE, 19.4)), mat=edge, part=sp))
    if tile.near:
        S.append(Solid(lambda p: sd_box(p, (a0, -0.004, 12.4), (a1, 0.008, 14.8)), rust, part=sp))
    for ar in bus.every(tile, 1.0, 0.62):
        def pillar(p, ar=ar):
            x, y, z = p
            k = np.clip((z * 0.866 - BPZ) / (14.0 - BPZ), 0, 1)
            return np.maximum(sd_box(p, (ar - 0.075, 0.030, BPZ), (ar + 0.075, 0.105, 14.4)), (np.abs(x / 90.5 - ar - 0.030 * k) - 0.026 - 0.020 * k) * 90.5 * 0.7)
        S.append(Solid(pillar, rust, part=sp))
    if a0 <= 0.40 <= a1:
        num = lambda ctx: np.where(((np.abs(ctx.a - 0.40) < 0.006) & (np.abs(ctx.z - 12.6) < 0.8))[:, None], np.array((240, 240, 240), float),
                                   np.array((34, 34, 38), float))
        S.append(Solid(lambda p: sd_box(p, (0.376, 0.112, 11.2), (0.424, 0.122, 14.0)), mat=num, part=sp, snow=False))
    return S + bus.signs(tile)


def slany_bus(tile):
    """Slaný: rows of clear shelters whose roofs are four small barrel vaults side by side, in dark
    blue-green frames, brown benches, ochre pavers and a sett-paved lane, blue railings (photos 2026-02-13
    Slaný, autobusové nádraží v noci; autobusové nádraží a kostel sv. Gotharda)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    frame, glass = (30, 66, 74), (200, 214, 214)
    S = [bus.platform(tile, (190, 160, 122), joints=0.022), bus.setts(tile), bus.stop_marking(tile)]
    p0, p1, n, zr = 0.10, 0.90, 4, 11.0
    w = (p1 - p0) / n
    if a0 <= p0 and p1 <= a1:
        def vaults(p, lift=0.0, t=0.7):
            x, y, z = p
            k = np.mod(x / 90.5 - p0, w) / w - 0.5
            top = (zr + 2.6 * np.sqrt(np.clip(1 - (2 * k) ** 2, 0, 1)) + lift) / 0.866
            d = np.maximum(z - top, top - t / 0.866 - z) * 0.6
            return np.maximum(np.maximum(d, np.maximum(p0 * 90.5 - x, x - p1 * 90.5)), np.maximum(0.012 * 90.5 - y, y - (B_EDGE - 0.01) * 90.5))
        S.append(Solid(vaults, glass, part=sp, glass=0.4, snow=False))
        for c0, c1 in ((0.012, 0.020), (B_EDGE - 0.018, B_EDGE - 0.010)):
            S.append(Solid(lambda p, c0=c0, c1=c1: np.maximum(vaults(p, 0.4, 1.2), np.maximum(c0 * 90.5 - p[1], p[1] - c1 * 90.5)), frame, part=sp))
        S.append(Solid(lambda p: sd_box(p, (p0, 0.012, BPZ + 0.9), (p1, 0.018, zr)), glass, part=sp, glass=0.5, snow=False))
        for k in range(n + 1):
            ar = p0 + k * w
            for cc in (0.016, B_EDGE - 0.014):
                S.append(Solid(lambda p, ar=ar, cc=cc: sd_box(p, (ar - 0.006, cc - 0.006, BPZ), (ar + 0.006, cc + 0.006, zr)), frame, part=sp))
            S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.005, 0.012, zr - 0.5), (ar + 0.005, B_EDGE - 0.010, zr + 0.3)), frame, part=sp))
        for z in (5.4, 8.4):
            S.append(Solid(lambda p, z=z: sd_box(p, (p0, 0.010, z - 0.25), (p1, 0.020, z + 0.25)), frame, part=sp, snow=False))
        S.append(Solid(lambda p: sd_box(p, (0.36, 0.030, BPZ + 1.3), (0.64, 0.062, BPZ + 1.9)), (120, 78, 52), part=sp))
    return S + bus.signs(tile)[:2 if ends(tile, 0.02)[0] <= 0.2 else 0]


for _m in (kolin_bus, pribram_bus, melnik_bus, beroun_bus, benesov_bus, slany_bus):
    _m.road = True
    _m.rooflights = {"lo": 0.42, "hi": 0.6, "zmin": 14.0}
pribram_bus.rooflights = {"lo": 0.42, "hi": 0.6, "zmin": 14.0, "glass": 0.75}


MODELS = {f"stc_{k}": v for k, v in dict(
    kolin=kolin, kolin_open=kolin_open, kutna_hora=kutna_hora, kutna_hora_open=kutna_hora_open, nymburk=nymburk, nymburk_open=nymburk_open,
    lysa=lysa, lysa_open=lysa_open, podebrady=podebrady, podebrady_open=podebrady_open, cesky_brod=cesky_brod,
    cesky_brod_open=cesky_brod_open, ricany=ricany, ricany_open=ricany_open, celakovice=celakovice, celakovice_open=celakovice_open,
    beroun=beroun, beroun_open=beroun_open, kralupy=kralupy, kralupy_open=kralupy_open,
    kolin_bus=kolin_bus, pribram_bus=pribram_bus, melnik_bus=melnik_bus, beroun_bus=beroun_bus, benesov_bus=benesov_bus, slany_bus=slany_bus).items()}

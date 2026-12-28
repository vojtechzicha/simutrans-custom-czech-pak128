"""Station buildings of the Moravskoslezský kraj (group StationsMSK) as 1x1 station extensions, on stationkit.py. Frame of
stations.py: x along the track, street front at large y, platforms at small y; seen from the street the small x is on the left.
Long buildings are pieces in a row; the order is at the top of station.yaml.

After the list of the Moravskoslezský timetable session of 2026-12-23 (stations.md in its registers folder) and the Wikimedia
Commons photographs named per model.
"""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box, sd_capsule, sd_cyl_z, sd_slab
from stationkit import apron, block, board, capsule, chimney, paint, seen, track_roof
from stations import box, gutter, row
from stations_hkk import A0, A1, ashlar, boards, chain, corners, doors, wall
from stations_olk import arches, flat_roof
from stations_pak import track_board
from stations_zlk import roof_solid
from village import flat, hip_prism, m, season_snow, sheet_metal, tiles

PANE, WHITE = (84, 98, 112), (246, 246, 242)
SLATE, BROWN = tiles((74, 74, 80)), tiles((96, 82, 76))
STREET, TRACK = (164, 162, 158), (170, 164, 156)


def stripes(xa, xb, z0, z1, base, pitch=m(0.42), d=16):
    """a grooved plaster: thin dark joints on what still has the wall's own colour"""
    def f(ctx, out):
        body = wall(ctx) & (np.linalg.norm(out - np.array(base, float), axis=1) < 24) & (ctx.z > z0) & (ctx.z < z1)
        return np.where((body & (np.mod(ctx.z, pitch) < pitch * 0.22))[:, None], out - d, out)
    return f


def bricks(base, d=10):
    """rows of bricks on what still has the wall's own colour"""
    def f(ctx, out):
        body = wall(ctx) & (np.linalg.norm(out - np.array(base, float), axis=1) < 24)
        r = np.floor(ctx.z / 0.9)
        out = np.where((body & (np.mod(ctx.z, 0.9) < 0.26))[:, None], out + d, out)
        return np.where((body & (np.mod(r * 5 + np.floor((ctx.x + ctx.y) / 0.014) * 3, 7) < 1))[:, None], out - d, out)
    return f


# ----------------------------------------------------------------- Ostrava-Svinov
S_OCHRE, S_TRIM = (232, 178, 92), (244, 206, 138)
SY0, SY1 = 0.30, 0.74


def svinov_old(rot, snow):
    """Ostrava-Svinov, the old hall: ochre grooved plaster, tall round-headed windows, a steep black slate roof with an iron comb and round
    gables with stone balls (photo Stanice Ostrava-Svinov 2026; Ostrava-Svinov, u kolejiště for the veranda)"""
    H = m(9.0)
    x0, x1 = 0.06, 0.94
    w = (62, 60, 62)
    f = chain(arches(row(5, x0 + 0.02, x1 - 0.02), 0.070, m(0.8), m(2.9), w, S_TRIM, 1), arches(row(5, x0 + 0.02, x1 - 0.02), 0.062, m(5.2), m(6.7), w, S_TRIM, 1),
              arches(row(5, x0 + 0.02, x1 - 0.02), 0.070, m(0.8), m(2.9), w, S_TRIM, -1), arches(row(5, x0 + 0.02, x1 - 0.02), 0.062, m(5.2), m(6.7), w, S_TRIM, -1),
              stripes(x0, x1, m(0.7), m(8.2), S_OCHRE))
    S = block(rot, snow, x0, x1, SY0, SY1, H, S_OCHRE, SLATE, trim=S_TRIM, glass=w, floors=(), n=1, nside=0, socle=(150, 140, 128), socle_z=m(0.6),
              bands=((m(4.2), m(4.7), S_TRIM), (m(8.3), m(9.0), S_TRIM)), shape="hip", rise=m(4.6), ridge=0.58, over=0.016, cornice=S_TRIM, extra=f)
    # the round gables on both fronts, each with three stone balls
    for y in (SY1 - 0.03, SY0 + 0.03):
        def gable(p, y=y):
            x, zz = p[0] / TW - 0.5, p[2] / ZW
            top = H + m(3.4) * np.sqrt(np.clip(1 - (x / 0.15) ** 2, 0, 1))
            return np.maximum(sd_box(p, (0.35, y - 0.03, H - 1), (0.65, y + 0.03, H + m(3.6))), (zz - top) * 0.5)

        def gm(ctx, y=y):
            out = flat(S_OCHRE, 5)(ctx)
            d = np.hypot((ctx.x - 0.5) * TW, (ctx.z - H - m(1.3)) * ZW)
            out = paint(out, wall(ctx) & (d < 5.0), S_TRIM)
            return paint(out, wall(ctx) & (d < 3.4), (70, 66, 64))
        S.append(rot.solid(gable, mat=gm))
        for bx_, bz in ((0.355, H + m(0.7)), (0.5, H + m(3.9)), (0.645, H + m(0.7))):
            S.append(rot.solid(lambda p, bx_=bx_, bz=bz, y=y: sd_capsule(p, (bx_, y, bz), (bx_, y, bz), 1.5), (214, 190, 150)))
    for x in np.arange(0.24, 0.77, 0.035):                     # the iron comb on the ridge
        S.append(capsule(rot, (x, (SY0 + SY1) / 2, H + m(4.5)), (x, (SY0 + SY1) / 2, H + m(5.4)), 0.28, (54, 56, 60)))
    S += track_roof(rot, A0, A1, SY0, m(4.4), depth=0.15, sheet=(104, 102, 100), post=(44, 92, 76), n=4, drop=0.6)
    return S + apron(rot, SY0, SY1, STREET, TRACK)


def svinov_glass(rot, snow):
    """Ostrava-Svinov, the glass hall of 2006: a tall glass box on slanting steel posts under a thin roof plate that juts out far to the
    street like the peak of a cap, a clock of white dots on the glass, low glass links to the neighbours (photos Ostrava-Svinov, nádražní
    budova; Stanice Ostrava-Svinov 2026; Ostrava, Svinov, panorama nádraží)"""
    x0, x1, y0, y1, H = 0.14, 0.86, 0.26, 0.70, m(10.4)
    steel = (150, 158, 164)

    def glass(ctx):
        k = np.clip(ctx.z / H, 0, 1)[:, None]
        out = np.array((52, 78, 92), float) * (1 - k) + np.array((112, 148, 162), float) * k + (ctx.n1[:, None] - 0.5) * 10
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        pane = np.mod(np.floor(s / 0.060) * 5 + np.floor(ctx.z / m(1.5)) * 3, 7) < 2                 # some panes mirror the sky
        out = np.where(pane[:, None], out + 22, out)
        out = np.where(((np.mod(s, 0.060) < 0.008) | (np.mod(ctx.z, m(1.5)) < 0.75))[:, None], np.array((164, 174, 180), float), out)
        f = seen(ctx)
        d = np.hypot((ctx.x - 0.44) * TW, (ctx.z - m(6.6)) * ZW)
        ang = np.arctan2((ctx.z - m(6.6)) * ZW, (ctx.x - 0.44) * TW)
        dots = f & (np.abs(d - 9.0) < 1.35) & (np.mod(ang + 0.13, np.pi / 6) < 0.27)
        hands = f & (d < 7.4) & ((np.abs((ctx.x - 0.44) * TW) < 0.8) & (ctx.z > m(6.6)) | (np.abs(ctx.z - m(6.6) - (ctx.x - 0.44) * TW * 0.35) < 0.7) & (ctx.x > 0.44))
        out = paint(out, dots | hands, (250, 250, 250))
        door = f & (ctx.z < m(2.6)) & (np.abs(ctx.x - 0.62) < 0.09)
        return paint(out, door & (np.mod(ctx.x, 0.030) > 0.005), (58, 74, 84))

    def zlo(a, c):
        return H + m(0.2) + m(2.4) * np.clip((c - 0.20) / 0.72, 0, 1)

    def plate(p):
        q = rot_free(p)
        return sd_slab(q, (0.06, 0.18), (0.94, 0.93), zlo, 1.5)

    def rot_free(p):
        return p
    S = [rot.solid(box(x0, x1, y0, y1, 0, H + m(0.4)), mat=glass),
         rot.solid(lambda p: np.maximum(sd_box(p, (x0, y0, H), (x1, y1, H + m(3))), (p[2] / ZW - zlo(p[0] / TW, p[1] / TW)) * ZW * 0.8), mat=glass),
         rot.solid(plate, mat=season_snow(sheet_metal((168, 172, 174)), snow, 0.5))]
    for x in np.linspace(x0 + 0.03, x1 - 0.03, 6):
        S.append(capsule(rot, (x, y1 + 0.012, 0), (x + 0.012, y1 + 0.030, H + m(1.6)), 0.75, steel))
    for a, b in ((A0, x0), (x1, A1)):
        S.append(rot.solid(box(a, b, 0.36, 0.60, 0, m(3.8)), mat=glass))
        S.append(rot.solid(box(a, b, 0.34, 0.63, m(3.8), m(4.2)), (168, 172, 174), snow=True))
    S.append(board(rot, 0.50, 0.74, y1 + 0.036, m(2.9), m(3.7)))
    S += track_roof(rot, A0, A1, y0, m(4.4), depth=0.13, sheet=(168, 172, 174), post=steel, n=4, drop=0.4)
    return S + apron(rot, y0, y1, STREET, TRACK)


def svinov_brick(rot, snow):
    """Ostrava-Svinov, the dark brown-red brick house beside the glass hall: three storeys, a projecting middle with a flat gable, white windows
    (photo Stanice Ostrava-Svinov 2026)"""
    B, T = (112, 66, 58), (132, 82, 70)
    fl = ((m(1.0), m(2.5)), (m(4.4), m(6.0)), (m(7.8), m(9.3)))
    S = block(rot, snow, 0.06, 0.94, 0.32, 0.66, m(10.4), B, SLATE, trim=WHITE, glass=(92, 104, 116), floors=fl, xs=(0.15, 0.26, 0.74, 0.85), nside=2, w=0.040,
              socle=(120, 110, 104), socle_z=m(0.6), bands=((m(3.5), m(3.8), T), (m(6.9), m(7.2), T)), rise=m(2.6), over=0.026, frame=0.005, extra=bricks(B))
    S += block(rot, snow, 0.34, 0.66, 0.30, 0.72, m(10.4), B, SLATE, trim=WHITE, glass=(92, 104, 116), floors=fl, xs=(0.41, 0.50, 0.59), nside=0, w=0.040,
               socle=(120, 110, 104), socle_z=m(0.6), bands=((m(3.5), m(3.8), T), (m(6.9), m(7.2), T)), shape="y", rise=m(2.6), over=0.03, frame=0.005, extra=bricks(B),
               gable=lambda ctx, out: bricks(B)(ctx, out))
    for x in (0.22, 0.78):
        S.append(chimney(rot, x, 0.49, m(12), m(14.4), (150, 128, 116), 0.022))
    return S + apron(rot, 0.30, 0.72, STREET, TRACK)


# ----------------------------------------------------------------- Frýdek-Místek
F_BRICK, F_STONE, F_WINE = (190, 88, 60), (206, 196, 176), (112, 48, 44)
F_GREEN = (40, 82, 66)
FY0, FY1 = 0.30, 0.68


def _fm_front(xs, xa, xb, H, floors, quoins=True):
    f = [bricks(F_BRICK, 8)]
    if quoins:
        f.append(corners(xa, xb, F_STONE, 0.016, m(0.9)))
    return chain(*f)


def frydek_pavilion(rot, snow):
    """Frýdek-Místek, one of the two pavilions: orange-red brick, pale stone frames and corner blocks, a shallow half-hipped gable boarded in
    wine-red wood over a frieze of the same boards (photos Frýdek, nádraží 1; Frýdek-Místek nádraží)"""
    H = m(7.8)
    fl = ((m(1.0), m(2.9)), (m(4.6), m(6.2)))

    def wood(ctx, out):
        out = boards(F_WINE)(ctx)
        w = (np.abs(ctx.z - H - m(1.1)) < m(0.45)) & (np.abs(np.abs(ctx.x - 0.5) - 0.028) < 0.017)
        return paint(out, w & (np.abs(ctx.n[:, 1]) > 0.7), (70, 80, 90))

    def frieze(ctx, out):
        out = _fm_front(None, 0.10, 0.90, H, fl)(ctx, out)
        on = wall(ctx) & (ctx.z > H - m(0.9))
        return np.where(on[:, None], boards(F_WINE)(ctx), out)
    S = block(rot, snow, A0, A1, FY0 + 0.05, FY1 - 0.04, m(6.6), F_BRICK, BROWN, trim=F_STONE, glass=PANE, floors=fl, xs=(), nside=1, w=0.05, socle=F_STONE, socle_z=m(0.6),
              bands=((m(3.7), m(4.0), F_STONE),), shape=None, extra=bricks(F_BRICK, 8))
    S.append(roof_solid(rot, snow, A0, A1, FY0 + 0.02, FY1 - 0.01, m(6.6), m(2.6), BROWN))
    S += block(rot, snow, 0.10, 0.90, FY0, FY1 + 0.03, H, F_BRICK, BROWN, trim=F_STONE, glass=PANE, floors=fl, n=4, nside=2, w=0.052, socle=F_STONE, socle_z=m(0.6),
               bands=((m(3.7), m(4.0), F_STONE),), shape="y", rise=m(2.7), over=0.034, gable=wood, extra=frieze)
    for x in (0.24, 0.76):
        S.append(chimney(rot, x, 0.48, m(9), m(10.6), (186, 92, 66)))
    S += track_roof(rot, A0, A1, FY0, m(4.0), depth=0.16, sheet=(98, 90, 86), post=F_GREEN, n=4, drop=0.6)
    S.append(rot.solid(box(A0, A1, FY0 - 0.162, FY0 - 0.150, m(3.3), m(3.8)), F_GREEN))
    return S + apron(rot, FY0, FY1 + 0.03, STREET, TRACK)


def frydek_middle(rot, snow):
    """Frýdek-Místek, the middle between the pavilions, set back: two storeys of brick, the dark canopy over the doors with the name board
    (photo Frýdek, nádraží 1)"""
    H = m(6.6)
    S = block(rot, snow, A0, A1, FY0 + 0.05, FY1 - 0.04, H, F_BRICK, BROWN, trim=F_STONE, glass=PANE, floors=((m(1.0), m(2.9)), (m(4.5), m(5.9))), xs=row(6), nside=0, w=0.050,
              socle=F_STONE, socle_z=m(0.6), bands=((m(3.7), m(4.0), F_STONE),), shape=None, extra=chain(bricks(F_BRICK, 8), doors((0.417, 0.583), 0.07, m(2.8), (84, 52, 42), "S")))
    S.append(roof_solid(rot, snow, A0, A1, FY0 + 0.02, FY1 - 0.01, H, m(2.6), BROWN))
    S.append(rot.solid(box(0.22, 0.78, FY1 - 0.04, FY1 + 0.10, m(3.2), m(3.6)), (62, 60, 62), snow=True))
    for x in (0.24, 0.41, 0.59, 0.76):
        S.append(rot.solid(lambda p, x=x: sd_cyl_z(p, x, FY1 + 0.085, 0.006, 0, m(3.2)), F_GREEN))
    S.append(board(rot, 0.36, 0.64, FY1 + 0.096, m(3.5), m(4.3)))
    for x in (0.3, 0.7):
        S.append(chimney(rot, x, 0.48, m(8), m(10.6), (186, 92, 66)))
    S += track_roof(rot, A0, A1, FY0 + 0.05, m(4.0), depth=0.21, sheet=(98, 90, 86), post=F_GREEN, n=4, drop=0.6)
    S.append(track_board(rot, 0.36, 0.64, FY0 - 0.162, m(3.2), m(4.0)))
    return S + apron(rot, FY0 + 0.05, FY1, STREET, TRACK)


def frydek_low(rot, snow):
    """Frýdek-Místek, the one-storey wing at both ends, brick with stone frames under a hipped brown roof"""
    H = m(4.4)
    S = block(rot, snow, 0.06, 0.94, FY0 + 0.02, FY1 - 0.03, H, (198, 104, 78), BROWN, trim=F_STONE, glass=PANE, floors=((m(1.0), m(3.0)),), n=5, nside=2, w=0.06,
              socle=F_STONE, socle_z=m(0.6), shape="hip", rise=m(2.8), ridge=0.55, over=0.03, extra=chain(bricks((198, 104, 78), 8), corners(0.06, 0.94, F_STONE, 0.014, m(0.9))))
    S.append(chimney(rot, 0.36, 0.49, m(6), m(8.4), (186, 92, 66)))
    return S + apron(rot, FY0, FY1, STREET, TRACK)


# ----------------------------------------------------------------- Opava východ
O_CREAM, O_TRIM, O_FOOT = (242, 226, 176), (250, 242, 212), (166, 174, 182)
O_WIN = (92, 74, 62)
OY0, OY1 = 0.32, 0.70


def _opava(x0, x1, H, storeys, n, hip, canopy=False):
    def model(rot, snow):
        """Opava východ: cream plaster with a grooved ground floor over a pale blue-grey foot, rows of round-headed windows in brown frames, a white
        cornice, dark hipped roofs with cream chimneys; the timber veranda on dark green cast-iron posts to the track (photos Nádraží Opava-východ;
        Opava, nádraží Opava - východ (1); Nádraží Opava východ, strana u kolejiště; Východní nádraží, Opava 2025 (2))"""
        xs = row(n, x0, x1)
        f = []
        for k in range(storeys):
            z0 = m(0.9 + 3.7 * k)
            for face in (1, -1):
                f.append(arches(xs, 0.050 if n > 4 else 0.060, z0, z0 + m(1.7), O_WIN if k == 0 else PANE, O_TRIM, face))
        f.append(stripes(x0, x1, m(0.8), m(3.6), O_CREAM))
        bands = [(m(3.7 * k), m(3.7 * k) + m(0.35), O_TRIM) for k in range(1, storeys)] + [(H - m(0.5), H, O_TRIM)]
        S = block(rot, snow, x0, x1, OY0, OY1, H, O_CREAM, SLATE, trim=O_TRIM, floors=((m(4.6), m(6.2)),) if storeys > 1 else (), xs=(), n=0, nside=2, w=0.05, socle=O_FOOT, socle_z=m(0.7),
                  bands=tuple(bands), shape=None, cornice=O_TRIM, extra=chain(*f))
        S.append(roof_solid(rot, snow, x0 - 0.02 * hip[0], x1 + 0.02 * hip[1], OY0 - 0.02, OY1 + 0.02, H, m(2.6 if storeys > 1 else 1.6), SLATE, hip[0], hip[1]))
        if storeys > 1:
            for x in (0.32, 0.70):
                S.append(chimney(rot, x, 0.51, H + m(1.2), H + m(3.6), O_CREAM, 0.022))
        if canopy:
            S.append(rot.solid(box(0.18, 0.82, OY1, OY1 + 0.10, m(3.2), m(3.55)), (52, 54, 58), snow=True))
            for x in row(5, 0.18, 0.82):
                S.append(capsule(rot, (x, OY1 + 0.09, m(3.2)), (x, OY1, m(2.2)), 0.4, (52, 54, 58)))
            S.append(board(rot, 0.37, 0.63, OY1 + 0.094, m(3.6), m(4.4)))
        S += track_roof(rot, A0, A1, OY0, m(4.3), depth=0.18, sheet=(120, 108, 100), post=F_GREEN, n=4, drop=0.6)
        S.append(rot.solid(box(A0, A1, OY0 - 0.182, OY0 - 0.170, m(3.5), m(4.0)), (134, 88, 60)))
        return S + apron(rot, OY0, OY1, STREET, (178, 150, 116))
    return model


# ----------------------------------------------------------------- Ostrava střed
C_WHITE, C_TRIM, C_WINE = (236, 236, 238), (218, 218, 222), (124, 36, 40)
C_SLATE = tiles((92, 82, 80), row_px=1.9)


def _wine(rot, x0, x1, y0, y1, z):
    return gutter(rot, x0, x1, y0, y1, z, 0.8, C_WINE)


def stred_house(rot, snow):
    """Ostrava střed, the two-storey house: smooth white plaster with raised frames, wine-red windows, gutters and roof edges, the middle stepping
    forward under a half-hipped gable, dark slates, white chimneys, the lean-to on thin posts along the platform (photos Ostrava střed, nádražní
    budova z kolejiště; Frýdlantská, nádraží Ostrava střed (01))"""
    H, G, y0, y1 = m(7.0), m(8.2), 0.32, 0.68
    fl = ((m(1.0), m(2.8)), (m(4.6), m(6.2)))
    S = block(rot, snow, 0.05, 0.95, y0, y1, H, C_WHITE, C_SLATE, trim=C_TRIM, glass=C_WINE, floors=fl, xs=(0.13, 0.24, 0.76, 0.87), nside=2, w=0.046, socle=(166, 164, 160),
              socle_z=m(0.6), bands=((m(3.8), m(4.1), C_TRIM),), rise=m(2.6), over=0.03, mullion=0.003)
    S.append(_wine(rot, 0.025, 0.975, y0 - 0.028, y1 + 0.028, H - 0.6))

    def tiny(ctx, out):
        w = (np.abs(ctx.z - G - m(1.3)) < m(0.4)) & (np.abs(np.abs(ctx.x - 0.5) - 0.018) < 0.011)
        return paint(out, w & (np.abs(ctx.n[:, 1]) > 0.7), C_WINE)
    S += block(rot, snow, 0.33, 0.67, y0 - 0.05, y1 + 0.05, G, C_WHITE, C_SLATE, trim=C_TRIM, glass=C_WINE, floors=fl, xs=(0.42, 0.50, 0.58), nside=0, w=0.040, socle=(166, 164, 160),
               socle_z=m(0.6), bands=((m(3.8), m(4.1), C_TRIM),), shape="y", rise=m(3.0), over=0.036, gable=tiny, mullion=0.003, doors=((0.50, 0.06, m(2.7)),), door=C_WINE)
    for x in (0.17, 0.83):
        S.append(chimney(rot, x, 0.5, m(8.6), m(11.4), (232, 232, 232), 0.020))
    # the red awning on the street, the board on both sides
    S.append(rot.solid(lambda p: np.maximum(np.hypot(p[0] - 0.5 * TW, (p[2] - m(2.8) * ZW)) - 0.075 * TW, sd_box(p, (0.42, y1 + 0.04, m(2.8)), (0.58, y1 + 0.13, m(5)))), C_WINE, snow=True))
    S.append(board(rot, 0.38, 0.62, y1 + 0.051, m(6.7), m(7.5)))
    S += track_roof(rot, A0, A1, y0 - 0.05, m(4.0), depth=0.16, sheet=(98, 90, 88), post=(92, 88, 86), n=5, drop=0.8)
    S.append(track_board(rot, 0.36, 0.64, y0 - 0.052, m(4.3), m(5.1)))
    return S + apron(rot, y0, y1 + 0.05, STREET, TRACK)


def stred_wing(rot, snow):
    """Ostrava střed, the low wing under its steep slate roof with small dormers and an eyebrow, wine-red windows and doors"""
    H, y0, y1 = m(4.4), 0.32, 0.66
    S = block(rot, snow, A0, A1, y0, y1, H, C_WHITE, C_SLATE, trim=C_TRIM, glass=C_WINE, floors=((m(1.0), m(2.7)),), xs=row(6), nside=0, w=0.044, socle=(166, 164, 160), socle_z=m(0.6),
              shape=None, mullion=0.003, extra=doors((0.42,), 0.06, m(2.7), C_WINE, "S"))
    S.append(roof_solid(rot, snow, A0, A1, y0 - 0.03, y1 + 0.03, H, m(4.0), C_SLATE))
    S.append(_wine(rot, A0, A1, y0 - 0.03, y1 + 0.03, H - 0.5))
    for x in (0.30, 0.74):
        S += block(rot, snow, x - 0.05, x + 0.05, y1 - 0.10, y1 - 0.01, H + m(1.5), (108, 60, 52), C_SLATE, shape="y", rise=m(0.9), over=0.014, floors=(), n=1, nside=0)
    S += track_roof(rot, A0, A1, y0, m(4.0), depth=0.16, sheet=(98, 90, 88), post=(92, 88, 86), n=5, drop=0.8)
    return S + apron(rot, y0, y1, STREET, TRACK)


# ----------------------------------------------------------------- Ostrava-Vítkovice
V_VIOLET, V_CONC, V_SAND = (74, 58, 130), (214, 210, 200), (206, 184, 148)


def vitkovice_hall(rot, snow):
    """Ostrava-Vítkovice (Josef Danda, 1967): a wide glazed hall whose front leans outwards, held by a row of pale concrete V supports, a flat box clad in dark violet-blue mosaic above and
    behind it with a thin white roof edge, the long flat canopy with a red-brown edge over the doors (photo Nádraží Ostrava-Vítkovice (1); drawn clean, as it looks after the repair)"""
    x0, x1, y0, H = 0.06, 0.94, 0.26, m(11.0)

    def box_mat(ctx):
        out = flat(V_VIOLET, 14)(ctx)
        out = np.where(((np.mod(ctx.x + ctx.y, 0.020) < 0.004) | (np.mod(ctx.z, 1.3) < 0.25))[:, None], out + 12, out)
        n = seen(ctx, "N") & (ctx.z > m(4.4)) & (ctx.z < m(9.0)) & (np.mod(ctx.x, 0.075) > 0.010)
        return paint(out, n, (108, 138, 152))

    def lean(p):                                              # the glass front, leaning out by 0.075 towards the top
        x, y, z = p[0] / TW, p[1] / TW, p[2] / ZW
        t = np.clip((z - m(3.8)) / m(5.2), 0, 1)
        return np.maximum(sd_box(p, (x0 + 0.03, 0.50, m(3.6)), (x1 - 0.03, 0.80, m(9.0))), (y - 0.690 - 0.075 * t) * TW * 0.9)

    def glass(ctx):
        f = ctx.n[:, 1] > 0.3
        out = np.array((86, 112, 128), float) + (ctx.n1[:, None] - 0.5) * 12
        u = np.mod(ctx.x - x0, 0.084) / 0.084
        t = np.clip((ctx.z - m(3.8)) / m(5.2), 0, 1)
        vee = f & (np.minimum(np.abs(u - 0.5 - 0.42 * t), np.abs(u - 0.5 + 0.42 * t)) < 0.10)          # the V supports: together at the foot, apart at the top
        out = np.where((f & (np.mod(ctx.z, m(1.3)) < 0.4))[:, None], out + 34, out)
        return paint(out, vee | (ctx.z > m(8.6)), V_CONC)

    def low(ctx):
        out = flat(V_SAND, 6)(ctx)
        f = np.abs(ctx.n[:, 1]) > 0.7
        return paint(out, f & (ctx.z < m(3.0)) & (np.mod(ctx.x, 0.066) > 0.012), (62, 74, 84))
    S = [rot.solid(box(A0, A1, y0, 0.70, 0, m(3.8)), mat=low), rot.solid(box(x0, x1, y0 + 0.02, 0.70, m(3.6), H), mat=box_mat), rot.solid(lean, mat=glass),
         rot.solid(box(x0 - 0.02, x1 + 0.02, y0, 0.79, H, H + m(0.4)), (244, 244, 240), snow=True), flat_roof(rot, x0 - 0.02, x1 + 0.02, y0, 0.79, H + m(0.35), (168, 166, 162)), rot.solid(box(A0, A1, 0.69, 0.86, m(3.3), m(3.75)), (134, 74, 58), snow=True)]
    S.append(board(rot, 0.36, 0.64, 0.862, m(3.6), m(4.5)))
    S += track_roof(rot, A0, A1, y0, m(4.0), depth=0.12, sheet=(120, 122, 124), post=(44, 160, 168), n=4, drop=0.0)
    return S + apron(rot, y0, 0.70, STREET, TRACK)


def vitkovice_wing(rot, snow):
    """Ostrava-Vítkovice, the long two-storey office wing: sand-coloured tiles below, above a band of windows and white panels in dark frames"""
    H, y0, y1 = m(7.4), 0.30, 0.68

    def w(ctx):
        out = flat(V_SAND, 6)(ctx)
        out = np.where(((np.mod(ctx.x + ctx.y, 0.026) < 0.004) & (ctx.z < m(3.8)))[:, None], out - 16, out)
        f = np.abs(ctx.n[:, 1]) > 0.7
        out = paint(out, f & (ctx.z > m(1.0)) & (ctx.z < m(2.8)) & (np.mod(ctx.x, 0.125) > 0.052), (76, 90, 102))
        up = wall(ctx) & (ctx.z > m(3.9)) & (ctx.z < m(7.0))
        out = paint(out, up, (240, 240, 236))
        out = paint(out, up & f & (ctx.z > m(4.9)) & (ctx.z < m(6.5)), (84, 104, 120))
        return paint(out, up & ((np.mod(ctx.x + ctx.y, 0.0625) < 0.007) | (np.abs(ctx.z - m(3.95)) < 0.5) | (np.abs(ctx.z - m(6.95)) < 0.5)), (62, 62, 66))
    S = [rot.solid(box(A0, A1, y0, y1, 0, H), mat=w), gutter(rot, A0, A1, y0 - 0.01, y1 + 0.01, H, m(0.35), (238, 238, 234)), flat_roof(rot, A0, A1, y0, y1, H + m(0.3), (128, 124, 120))]
    return S + apron(rot, y0, y1, STREET, TRACK)


def vitkovice_bridge(rot, snow):
    """Ostrava-Vítkovice, the piece the footbridge leaves from: the office wing with the violet block on its roof, out of which the closed way of msk_bridge.py runs at first-floor height to the
    tracks (photos Ostrava-Vítkovice (GM-00-084), (GM-00-087))"""
    import core
    import msk_bridge as B
    s = core.STRETCH[1]
    x0, x1, top = 0.5 - B.HW, 0.5 + B.HW, (B.DECK + B.WALL) / s

    def way(ctx):
        return B.windows(np.where(np.abs(ctx.x - 0.5) > B.HW - 0.004, ctx.y, ctx.x), ctx.z * s - B.DECK)

    def violet(ctx):
        out = flat(V_VIOLET, 14)(ctx)
        out = np.where(((np.mod(ctx.x + ctx.y, 0.020) < 0.004) | (np.mod(ctx.z, 1.3) < 0.25))[:, None], out + 12, out)
        return paint(out, seen(ctx, "S") & (ctx.z > m(7.9)) & (ctx.z < m(9.0)) & (np.mod(ctx.x, 0.075) > 0.010), (108, 138, 152))
    S = vitkovice_wing(rot, snow)
    S += [rot.solid(box(0.27, 0.73, 0.262, 0.60, 0, m(9.6)), mat=violet), rot.solid(box(0.258, 0.742, 0.250, 0.612, m(9.6), m(9.95)), (244, 244, 240), snow=True),
          flat_roof(rot, 0.258, 0.742, 0.250, 0.612, m(9.9), (168, 166, 162)),
          rot.solid(box(x0, x1, 0.0, 0.27, (B.DECK - 2.6) / s, B.DECK / s), (92, 94, 98)), rot.solid(box(x0, x1, 0.0, 0.27, B.DECK / s, top), mat=way),
          rot.solid(box(x0 - 0.008, x1 + 0.008, 0.0, 0.27, top, top + 1.5 / s), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], np.array(B.ROOF, float), np.array(B.BLUE, float)), snow=True)]
    for x in (x0 + 0.020, x1 - 0.020):
        S.append(rot.solid(box(x - 0.011, x + 0.011, 0.045, 0.067, 0, (B.DECK - 2.6) / s), B.BLUE))
    return S


# ----------------------------------------------------------------- Český Těšín, Suchdol nad Odrou: one brick pattern
T_RED, T_YEL, T_WIN = (186, 84, 56), (222, 178, 108), (94, 66, 52)


def _tesin_wall(xs, storeys, xa, xb, H, w=0.050, sides=()):
    """orange-red brick with corner pillars, stripes and window arches of sand-yellow brick, a row of brick teeth under the eaves"""
    f = [bricks(T_RED, 9)]
    for k in range(storeys):
        z0 = m(1.0 + 4.0 * k)
        for face in (1, -1):
            f.append(arches(xs, w, z0, z0 + m(1.7), T_WIN if k == 0 else (84, 92, 100), T_YEL, face))

    def trim(ctx, out):
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x - xa), np.abs(ctx.x - xb)), 9)
        out = paint(out, wall(ctx) & (s < 0.030), T_YEL)
        for z in [m(4.0 * k) for k in range(1, storeys)] + [m(0.75)]:
            out = paint(out, wall(ctx) & (np.abs(ctx.z - z) < 0.8), T_YEL)
        top = wall(ctx) & (ctx.z > H - m(0.75))
        return np.where(top[:, None], np.where((np.mod(ctx.x + ctx.y, 0.026) < 0.013)[:, None], np.array(T_YEL, float), np.array((150, 68, 48), float)), out)
    return chain(*f, trim)


def tesin_pavilion(rot, snow):
    """Český Těšín, a two-storey pavilion with a low gable like a temple front, round-headed brown windows, the black iron canopy on curved brackets over the steps (photos Český Těšín (train
    station) (01); Dworzec kolejowy w Czeskim Cieszynie, 04-2020)"""
    H, xa, xb, y0, y1 = m(8.8), 0.10, 0.90, 0.28, 0.74
    S = block(rot, snow, xa, xb, y0, y1, H, T_RED, tiles((96, 84, 80)), trim=T_YEL, glass=T_WIN, floors=((m(1.0), m(2.9)), (m(5.0), m(6.8))), xs=(), nside=3, w=0.050, socle=(150, 140, 128), socle_z=m(0.6), shape="y", rise=m(2.0),
              over=0.028, cornice=T_YEL, extra=_tesin_wall(row(4, xa + 0.04, xb - 0.04), 2, xa, xb, H), gable=lambda ctx, out: paint(bricks(T_RED, 9)(ctx, out), np.hypot((ctx.x - 0.5) * TW, (ctx.z - H - m(0.8)) * ZW) < 3.2, T_YEL))
    S.append(rot.solid(box(0.30, 0.70, y1, y1 + 0.11, m(3.4), m(3.7)), (46, 48, 52), snow=True))
    for x in (0.32, 0.44, 0.56, 0.68):
        S.append(capsule(rot, (x, y1 + 0.10, m(3.4)), (x, y1, m(2.0)), 0.45, (46, 48, 52)))
    S.append(board(rot, 0.38, 0.62, y1 + 0.104, m(3.6), m(4.4)))
    for x in (0.24, 0.76):
        S.append(chimney(rot, x, 0.5, m(9.4), m(12.0), (176, 92, 64), 0.022))
    S += track_roof(rot, A0, A1, y0, m(4.0), depth=0.15, sheet=(92, 92, 94), post=(56, 60, 64), n=4, drop=0.6)
    return S + apron(rot, y0, y1, STREET, TRACK)


def tesin_low(rot, snow):
    """Český Těšín, the one-storey part between the pavilions with its row of round-headed windows"""
    H, y0, y1 = m(5.0), 0.32, 0.68
    S = block(rot, snow, A0, A1, y0, y1, H, T_RED, tiles((96, 84, 80)), trim=T_YEL, floors=(), xs=(), n=0, nside=0, socle=(150, 140, 128), socle_z=m(0.6), shape=None, cornice=T_YEL, extra=_tesin_wall(row(6), 1, -9, 9, H, 0.066))
    S.append(roof_solid(rot, snow, A0, A1, y0 - 0.02, y1 + 0.02, H, m(1.7), tiles((96, 84, 80))))
    S.append(chimney(rot, 0.34, 0.5, m(5.6), m(8.0), (176, 92, 64), 0.022))
    S += track_roof(rot, A0, A1, y0, m(4.0), depth=0.19, sheet=(92, 92, 94), post=(56, 60, 64), n=4, drop=0.6)
    return S + apron(rot, y0, y1, STREET, TRACK)


def suchdol_house(rot, snow):
    """Suchdol nad Odrou, the two-storey house of red brick with yellow-brick corners, bands and arches, a gable with a round window to the track (photo Suchdol nad Odrou, Staniční budova
    (březen 2024))"""
    H, xa, xb, y0, y1 = m(8.4), 0.12, 0.88, 0.26, 0.74
    S = block(rot, snow, xa, xb, y0, y1, H, T_RED, tiles((132, 92, 72)), trim=T_YEL, glass=T_WIN, floors=((m(1.0), m(2.9)), (m(5.0), m(6.7))), xs=(), nside=4, w=0.050, socle=(170, 158, 140), socle_z=m(0.6), shape="y", rise=m(3.0),
              over=0.040, extra=_tesin_wall((0.31, 0.50, 0.69), 2, xa, xb, H, 0.062), gable=lambda ctx, out: paint(paint(bricks(T_RED, 9)(ctx, out), np.hypot((ctx.x - 0.5) * TW, (ctx.z - H - m(1.1)) * ZW) < 4.4, T_YEL),
                                                                                                          np.hypot((ctx.x - 0.5) * TW, (ctx.z - H - m(1.1)) * ZW) < 2.8, (70, 74, 80)))
    S.append(chimney(rot, 0.68, 0.50, m(10), m(12.8), (196, 150, 100), 0.022))
    return S + apron(rot, y0, y1, STREET, TRACK)


def suchdol_hall(rot, snow):
    """Suchdol nad Odrou, the low hall with the black veranda on iron posts and the blue board"""
    H, y0, y1 = m(5.2), 0.36, 0.68
    S = block(rot, snow, A0, A1, y0, y1, H, T_RED, tiles((132, 92, 72)), trim=T_YEL, floors=(), xs=(), n=0, nside=0, socle=(170, 158, 140), socle_z=m(0.6), shape=None, extra=_tesin_wall(row(5), 1, -9, 9, H, 0.066))
    S.append(roof_solid(rot, snow, A0, A1, y0 - 0.03, y1 + 0.03, H, m(2.2), tiles((132, 92, 72))))
    S += track_roof(rot, A0, A1, y0, m(4.4), depth=0.21, sheet=(70, 72, 76), post=(44, 48, 50), n=5, drop=0.6)
    S.append(track_board(rot, 0.36, 0.64, y0 - 0.212, m(3.7), m(4.6)))
    return S + apron(rot, y0, y1, STREET, TRACK)


def suchdol_block(rot, snow):
    """Suchdol nad Odrou, the larger block, more yellow, with a mansard-like brown roof and a green iron railing on top"""
    H, xa, xb, y0, y1 = m(8.8), 0.08, 0.92, 0.26, 0.74
    Y = (226, 184, 122)

    def w(ctx, out):
        out = _tesin_wall(row(5, xa + 0.04, xb - 0.04), 2, xa, xb, H, 0.050)(ctx, out)
        return paint(out, wall(ctx) & (np.mod(ctx.x + ctx.y, 0.168) < 0.020) & (ctx.z > m(4.2)) & (ctx.z < H - m(0.8)), (190, 90, 62))
    S = block(rot, snow, xa, xb, y0, y1, H, Y, tiles((116, 86, 74)), trim=(248, 226, 176), glass=T_WIN, floors=((m(1.0), m(2.9)), (m(5.0), m(6.7))), xs=(), nside=4, w=0.050, socle=(170, 158, 140), socle_z=m(0.6), shape=None, cornice=(236, 200, 140), extra=w)

    def mans(p):
        x, y, z = p[0] / TW, p[1] / TW, p[2] / ZW
        t = np.clip((z - H) / m(2.8), 0, 1)
        d = np.maximum(np.maximum(xa - 0.02 + 0.10 * t - x, x - (xb + 0.02 - 0.10 * t)), np.maximum(y0 - 0.02 + 0.10 * t - y, y - (y1 + 0.02 - 0.10 * t)))
        return np.maximum(d * TW * 0.75, np.maximum(H * ZW - p[2], p[2] - (H + m(2.8)) * ZW))
    S.append(rot.solid(mans, mat=season_snow(tiles((116, 86, 74)), snow, 0.5)))
    zt = H + m(2.8)

    def rail(ctx):
        return np.where(((np.mod(ctx.x + ctx.y, 0.024) < 0.010) | (ctx.z > zt + m(0.75)))[:, None], np.array((52, 116, 88), float), np.array((104, 112, 104), float))
    for a, b, c, d in ((xa + 0.09, xb - 0.09, y0 + 0.09, y0 + 0.094), (xa + 0.09, xb - 0.09, y1 - 0.094, y1 - 0.09), (xa + 0.09, xa + 0.094, y0 + 0.09, y1 - 0.09), (xb - 0.094, xb - 0.09, y0 + 0.09, y1 - 0.09)):
        S.append(rot.solid(box(a, b, c, d, zt, zt + m(1.0)), mat=rail))
    for x in (0.36, 0.64):
        S.append(chimney(rot, x, 0.5, zt, zt + m(1.9), (206, 160, 108), 0.022))
    return S + apron(rot, y0, y1, STREET, TRACK)


# ----------------------------------------------------------------- Bohumín
B_OFF, B_TRIM, B_WINE = (238, 240, 238), (222, 228, 226), (126, 40, 46)


def bohumin_front(rot, snow):
    """Bohumín (1904), the tall middle front: off-white plaster, wine-red windows and doors, a stepped gable, small stone towers on its corners, the canopy on green iron brackets over three big
    doors (photo Fasada Dworca kolejowego w Bohuminie)"""
    H, xa, xb, y0, y1 = m(9.6), 0.14, 0.86, 0.26, 0.76

    def w(ctx, out):
        s = np.abs(ctx.x - 0.5)
        ns = np.abs(ctx.n[:, 1]) > 0.7
        out = paint(out, ns & (np.abs(np.mod(ctx.x - 0.14, 0.18) - 0.0) < 0.010) & (ctx.z > m(4.2)), B_TRIM)
        out = paint(out, ns & (ctx.z < m(3.0)) & (np.abs(np.mod(ctx.x - 0.20, 0.20) - 0.10) < 0.062) & (s < 0.32), B_WINE)
        out = paint(out, ns & (ctx.z < m(2.7)) & (np.abs(np.mod(ctx.x - 0.20, 0.20) - 0.10) < 0.046) & (s < 0.32), (92, 82, 72))
        return paint(out, wall(ctx) & ((np.abs(ctx.z - m(4.1)) < 1.0) | (np.abs(ctx.z - m(8.9)) < 1.4)), B_TRIM)
    S = block(rot, snow, xa, xb, y0, y1, H, B_OFF, SLATE, trim=B_TRIM, glass=B_WINE, floors=((m(5.2), m(7.4)),), xs=(0.28, 0.50, 0.72), nside=2, w=0.070, socle=(160, 158, 154), socle_z=m(0.5), shape=None, cornice=B_TRIM, extra=w, mullion=0.006)

    def gable(p):
        x, z = np.abs(p[0] / TW - 0.5), p[2] / ZW
        top = H + m(0.5) + np.where(x < 0.065, m(5.0), m(3.6) * np.clip(1 - x / 0.36, 0, 1))
        d = np.minimum(sd_box(p, (xa, y0, H), (xb, y0 + 0.05, H + m(5.8))), sd_box(p, (xa, y1 - 0.05, H), (xb, y1, H + m(5.8))))
        return np.maximum(d, (z - top) * 0.5)

    def gm(ctx):
        out = flat(B_OFF, 4)(ctx)
        w_ = (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - 0.5) < 0.040) & (np.abs(ctx.z - H - m(1.6)) < m(0.8))
        out = paint(out, w_, B_WINE)
        return paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - 0.5) < 0.045) & (np.abs(ctx.z - H - m(4.0)) < m(0.7)), B_TRIM)
    S += [rot.solid(gable, mat=gm), roof_solid(rot, snow, xa + 0.02, xb - 0.02, y0 + 0.04, y1 - 0.04, H, m(3.0), SLATE, True, True, 0.16)]
    S.append(rot.solid(box(0.42, 0.58, y1 - 0.055, y1 + 0.006, H + m(5.5), H + m(6.0)), B_TRIM, snow=True))
    for x in (xa + 0.035, xb - 0.035):
        for y in (y0 + 0.030, y1 - 0.030):
            S += [rot.solid(box(x - 0.035, x + 0.035, y - 0.030, y + 0.030, H, H + m(1.7)), B_OFF), rot.solid(box(x - 0.042, x + 0.042, y - 0.037, y + 0.037, H + m(1.7), H + m(2.0)), B_TRIM, snow=True)]
    for y, d in ((y1, 1), (y0, -1)):
        a, b = (y, y + 0.10) if d > 0 else (y - 0.10, y)
        S.append(rot.solid(box(0.10, 0.90, a, b, m(3.5), m(3.85)), (54, 60, 58), snow=True))
        for x in (0.14, 0.38, 0.62, 0.86):
            S.append(capsule(rot, (x, y + d * 0.09, m(3.5)), (x, y, m(2.1)), 0.5, (36, 92, 66)))
    S += [board(rot, 0.37, 0.63, y1 + 0.012, m(4.4), m(5.3)), track_board(rot, 0.37, 0.63, y0 - 0.004, m(4.4), m(5.3))]
    return S + apron(rot, y0, y1, STREET, TRACK)


def bohumin_wing(rot, snow):
    """Bohumín, the long one-storey wing with round-headed windows under a low dark roof"""
    H, y0, y1 = m(5.0), 0.32, 0.68
    S = block(rot, snow, A0, A1, y0, y1, H, B_OFF, SLATE, trim=B_TRIM, floors=(), xs=(), n=0, nside=0, socle=(160, 158, 154), socle_z=m(0.5), shape=None, cornice=B_TRIM,
              extra=chain(arches(row(6), 0.062, m(1.0), m(2.8), B_WINE, B_TRIM, 1), arches(row(6), 0.062, m(1.0), m(2.8), B_WINE, B_TRIM, -1)))
    S.append(roof_solid(rot, snow, A0, A1, y0 - 0.02, y1 + 0.02, H, m(1.8), SLATE))
    S += track_roof(rot, A0, A1, y0, m(4.2), depth=0.15, sheet=(110, 114, 116), post=(36, 92, 66), n=4, drop=0.6)
    return S + apron(rot, y0, y1, STREET, TRACK)


def bohumin_pavilion(rot, snow):
    """Bohumín, the two-storey pavilion at the end of the wings"""
    H, xa, xb, y0, y1 = m(8.0), 0.10, 0.90, 0.28, 0.72
    S = block(rot, snow, xa, xb, y0, y1, H, B_OFF, SLATE, trim=B_TRIM, glass=B_WINE, floors=((m(5.0), m(6.8)),), n=4, nside=3, w=0.050, socle=(160, 158, 154), socle_z=m(0.5), bands=((m(4.0), m(4.4), B_TRIM),), shape="hip", rise=m(2.2), ridge=0.4,
              cornice=B_TRIM, extra=chain(arches(row(4, xa, xb), 0.058, m(1.0), m(2.5), B_WINE, B_TRIM, 1), arches(row(4, xa, xb), 0.058, m(1.0), m(2.5), B_WINE, B_TRIM, -1)))
    return S + apron(rot, y0, y1, STREET, TRACK)


# ----------------------------------------------------------------- Karviná hl.n., Studénka, Bruntál, Ostrava hl.n., Havířov
K_GREY, K_RED = (222, 222, 218), (188, 76, 56)


def karvina_hall(rot, snow):
    """Karviná hl.n., the long low hall of the 1960s: light grey-white plaster with brick-red bands, foot and window pillars, a gallery along the upper windows, a short brick-red block with a
    round clock of white strokes (photos Karviná hlavní nádraží a autobusové nádraží (01); Karviná hlavní nádraží, od jihozápadu)"""
    H, y0, y1 = m(7.8), 0.30, 0.70

    def w(ctx):
        out = flat(K_GREY, 6)(ctx)
        f = np.abs(ctx.n[:, 1]) > 0.7
        for a, b in ((1.0, 2.9), (4.7, 6.6)):
            z = f & (ctx.z > m(a)) & (ctx.z < m(b))
            out = paint(out, z & (np.mod(ctx.x, 0.090) < 0.062), (86, 100, 114))
            out = paint(out, z & (np.mod(ctx.x, 0.090) >= 0.062), K_RED if a < 4 else K_GREY)
        out = paint(out, wall(ctx) & ((ctx.z < m(0.7)) | (ctx.z > H - m(0.5))), K_RED)
        return paint(out, seen(ctx) & (np.abs(ctx.z - m(4.1)) < 0.6), (150, 156, 160))
    S = [rot.solid(box(A0, A1, y0, y1, 0, H), mat=w), flat_roof(rot, A0, A1, y0, y1, H, (132, 128, 124)), rot.solid(box(0.58, 0.86, y0 + 0.02, y1 + 0.03, 0, m(10.6)), mat=lambda ctx: _strokes(ctx, 0.72, m(8.6), K_RED))]

    def rail(ctx):
        return np.where(((np.mod(ctx.x, 0.020) < 0.007) | (ctx.z > m(4.95)))[:, None], np.array((92, 98, 104), float), np.array((196, 200, 202), float))
    S += [rot.solid(box(A0, 0.58, y1, y1 + 0.055, m(3.8), m(4.1)), (206, 206, 202), snow=True), rot.solid(box(A0, 0.58, y1 + 0.050, y1 + 0.055, m(4.1), m(5.1)), mat=rail)]
    S.append(board(rot, 0.16, 0.44, y1 + 0.056, m(3.2), m(4.0)))
    S += track_roof(rot, A0, A1, y0, m(4.0), depth=0.13, sheet=(150, 152, 154), post=(150, 154, 158), n=4, drop=0.0)
    return S + apron(rot, y0, y1, STREET, TRACK)


def _strokes(ctx, xc, zc, col):
    out = flat(col, 7)(ctx)
    f = seen(ctx)                                             # the street side only: over the hall's roof the back shows half a clock
    d, ang = np.hypot((ctx.x - xc) * TW, (ctx.z - zc) * ZW), np.arctan2((ctx.z - zc) * ZW, (ctx.x - xc) * TW)
    out = paint(out, f & (np.abs(d - 6.6) < 1.1) & (np.mod(ang + 0.13, np.pi / 6) < 0.26), (246, 246, 242))
    return paint(out, f & (d < 5.0) & (((np.abs((ctx.x - xc) * TW) < 0.6) & (ctx.z > zc)) | ((np.abs(ctx.z - zc) < 0.6) & (ctx.x > xc))), (246, 246, 242))


def karvina_wing(rot, snow):
    """Karviná hl.n., the low wing with a white wall carrying a large clay-coloured relief of miners"""
    H, y0, y1 = m(4.8), 0.30, 0.74

    def w(ctx):
        out = flat((240, 240, 236), 5)(ctx)
        out = paint(out, wall(ctx) & ((ctx.z < m(0.6)) | (ctx.z > H - m(0.4))), K_RED)
        f = seen(ctx)
        u, z = (ctx.x - 0.36) * TW * 0.66, (ctx.z - m(2.3)) * ZW * 0.72
        fig = np.zeros(ctx.z.size, bool)
        for cx, cz, rx, rz in ((-7, 0.5, 3.0, 5.2), (-1, 1.2, 3.4, 5.6), (5.5, 0.2, 3.0, 5.0), (-7, 5.4, 1.8, 1.7), (-1, 6.4, 1.8, 1.7), (5.5, 5.0, 1.8, 1.7), (1.5, -1.6, 9.0, 1.5)):
            fig |= ((u - cx) / rx) ** 2 + ((z - cz) / rz) ** 2 < 1
        clay = np.array((186, 132, 88), float) + (np.mod(np.floor(u / 1.3) * 3 + np.floor(z / 1.5) * 5, 7)[:, None] - 3) * 9
        out = np.where((f & fig)[:, None], clay, out)
        win = f & (ctx.x > 0.66) & (ctx.x < 0.94) & (ctx.z > m(1.0)) & (ctx.z < m(3.0)) & (np.mod(ctx.x - 0.66, 0.070) > 0.012)
        return paint(out, win | (seen(ctx, "N") & (ctx.z > m(1.2)) & (ctx.z < m(2.8)) & (np.mod(ctx.x, 0.125) > 0.055)), (86, 100, 114))
    S = [rot.solid(box(A0, 0.97, y0, y1, 0, H), mat=w), flat_roof(rot, A0, 0.97, y0, y1, H, (132, 128, 124))]
    return S + apron(rot, y0, y1, STREET, TRACK)


def studenka_middle(rot, snow):
    """Studénka, the middle: a higher cream block with a tall glass front in a black grid under a pointed glass roof, a clock in it, the half-round flat canopy over the entrance (photo Studénka,
    nádraží)"""
    C, H, y0, y1 = (238, 226, 194), m(9.4), 0.28, 0.72

    def w(ctx, out=None):
        out = flat(C, 5)(ctx)
        f = np.abs(ctx.n[:, 1]) > 0.7
        g = f & (np.abs(ctx.x - 0.5) < 0.155) & (ctx.z > m(4.2))
        out = paint(out, g, (118, 158, 176))
        return paint(out, g & ((np.mod(ctx.x - 0.345, 0.0517) < 0.008) | (np.mod(ctx.z, m(1.2)) < 0.5)), (40, 44, 50))

    def tent(p):
        x, z = np.abs(p[0] / TW - 0.5), p[2] / ZW
        return np.maximum(sd_box(p, (0.335, y0 - 0.006, H - m(1.0)), (0.665, y1 + 0.006, H + m(3.4))), (z - H - m(2.9) * (1 - x / 0.165)) * ZW * 0.5)

    def tm_(ctx):
        out = np.tile(np.array((140, 180, 196), float), (ctx.z.size, 1))
        grid = (np.mod(ctx.x - 0.345, 0.0517) < 0.008) | (np.mod(ctx.y, 0.055) < 0.008) | (np.abs(ctx.z - H - m(2.9) * (1 - np.abs(ctx.x - 0.5) / 0.165)) < 0.9)
        out = paint(out, grid & (np.abs(ctx.n[:, 1]) > 0.5) | (np.mod(ctx.y, 0.055) < 0.008), (40, 44, 50))
        d = np.hypot((ctx.x - 0.5) * TW, (ctx.z - H - m(0.6)) * ZW)
        return paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (d < 4.2), (246, 246, 244))
    S = [rot.solid(box(0.10, 0.90, y0, y1, 0, H), mat=w), gutter(rot, 0.10, 0.90, y0, y1, H, m(0.25), (226, 214, 184)), rot.solid(tent, mat=tm_)]
    S.append(rot.solid(lambda p: np.maximum(np.maximum(np.hypot(p[0] - 0.5 * TW, p[1] - (y1 - 0.12) * TW) - 0.30 * TW, (y1 - 0.02) * TW - p[1]), np.maximum(m(3.4) * ZW - p[2], p[2] - m(4.1) * ZW)), (232, 222, 196), snow=True))
    S.append(rot.solid(box(0.30, 0.70, y1, y1 + 0.03, 0, m(3.2)), (74, 88, 98)))
    S += _studenka(rot, snow, A0, 0.10) + _studenka(rot, snow, 0.90, A1)
    S.append(board(rot, 0.40, 0.60, y1 + 0.175, m(3.4), m(4.2)))
    S += track_roof(rot, A0, A1, 0.32, m(4.0), depth=0.15, sheet=(150, 152, 154), post=(74, 78, 84), n=4, drop=0.0)
    return S + apron(rot, y0, y1, STREET, TRACK)


def _studenka(rot, snow, x0, x1):
    Y, y0, y1, H = (244, 224, 158), 0.32, 0.68, m(6.8)
    S = block(rot, snow, x0, x1, y0, y1, H, Y, tiles((148, 80, 62)), trim=(236, 214, 150), glass=PANE, floors=((m(1.1), m(2.5)), (m(4.3), m(5.7))), xs=row(6) if x1 - x0 > 0.5 else (), nside=0, w=0.050, socle=(168, 158, 140), socle_z=m(0.5), shape=None, frame=0.003)
    S.append(roof_solid(rot, snow, x0, x1, y0 - 0.03, y1 + 0.03, H, m(2.8), tiles((148, 80, 62))))
    return S


def studenka_wing(rot, snow):
    """Studénka, the long two-storey wing: pale yellow plaster, small square windows, red-brown tiles"""
    S = _studenka(rot, snow, A0, A1) + track_roof(rot, A0, A1, 0.32, m(4.0), depth=0.15, sheet=(150, 152, 154), post=(74, 78, 84), n=4, drop=0.0)
    return S + apron(rot, 0.32, 0.68, STREET, TRACK)


BR_SAND, BR_LIGHT = (226, 190, 122), (240, 212, 152)


def _bruntal(part):
    def model(rot, snow):
        """Bruntál: two storeys of sand-yellow plaster, the ground floor grooved, dark window frames, a low grey roof; the middle steps forward and ends in a curved gable with a round field, small stone
        balls and vases on its corners, a wide window and a glass canopy on black brackets over three brown doors (photo Bruntál train station (2026-09))"""
        H, y0, y1 = m(8.0), 0.32, 0.68
        kw = dict(trim=BR_LIGHT, glass=(74, 82, 94), socle=(166, 158, 146), socle_z=m(0.7), bands=((m(3.8), m(4.2), BR_LIGHT),), cornice=BR_LIGHT, extra=stripes(-1, 2, m(0.7), m(3.8), BR_SAND, m(0.6), 18))
        S = block(rot, snow, A0, A1, y0, y1, H, BR_SAND, SLATE, floors=((m(1.1), m(2.9)), (m(5.0), m(6.7))), xs=row(6) if part == "wing" else (0.06, 0.94), nside=0, w=0.050, shape=None, **kw)
        S.append(roof_solid(rot, snow, A0, A1, y0 - 0.02, y1 + 0.02, H, m(1.9), sheet_metal((128, 130, 134))))
        if part == "middle":
            xa, xb, ya, yb, G = 0.16, 0.84, y0 - 0.03, y1 + 0.05, m(8.6)

            def f(ctx, out):
                out = kw["extra"](ctx, out)
                ns = np.abs(ctx.n[:, 1]) > 0.7
                for zc in (0,):
                    d = ns & (ctx.z < m(2.9)) & (np.abs(np.mod(ctx.x - 0.29, 0.14) - 0.07) < 0.045) & (np.abs(ctx.x - 0.5) < 0.21)
                    out = paint(out, d, (112, 70, 50))
                w = ns & (np.abs(ctx.x - 0.5) < 0.16) & (ctx.z > m(5.0)) & (ctx.z < m(7.2))
                return paint(paint(out, w, (74, 82, 94)), w & ((np.mod(ctx.x - 0.34, 0.053) < 0.008) | (np.abs(ctx.z - m(6.4)) < 0.4)), BR_LIGHT)
            S += block(rot, snow, xa, xb, ya, yb, G, BR_SAND, SLATE, floors=(), xs=(), n=0, nside=0, shape=None, **{**kw, "extra": f})

            def gable(p):
                x, z = np.abs(p[0] / TW - 0.5), p[2] / ZW
                top = G + m(0.4) + np.where(x < 0.12, m(3.0) * np.sqrt(np.clip(1 - (x / 0.16) ** 2, 0, 1)), m(1.9) * np.clip(1 - (x - 0.12) / 0.16, 0, 1) ** 2 + m(0.2))
                d = np.minimum(sd_box(p, (xa + 0.03, ya, G), (xb - 0.03, ya + 0.045, G + m(4))), sd_box(p, (xa + 0.03, yb - 0.045, G), (xb - 0.03, yb, G + m(4))))
                return np.maximum(d, (z - top) * 0.45)

            def gm(ctx):
                out = flat(BR_LIGHT, 5)(ctx)
                d = np.hypot((ctx.x - 0.5) * TW, (ctx.z - G - m(1.5)) * ZW)
                return paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (d < 4.6) & (d > 3.0), (198, 156, 96))
            S += [rot.solid(gable, mat=gm), flat_roof(rot, xa, xb, ya, yb, G + m(0.35), (128, 126, 122))]
            for x in (xa + 0.05, xb - 0.05, 0.34, 0.66):
                for y in (ya + 0.022, yb - 0.022):
                    S.append(rot.solid(lambda p, x=x, y=y: sd_capsule(p, (x, y, G + m(0.9)), (x, y, G + m(1.5)), 1.5), BR_LIGHT))
            S.append(rot.solid(box(0.26, 0.74, yb, yb + 0.10, m(3.35), m(3.55)), (150, 172, 180), snow=True))
            for x in (0.28, 0.43, 0.57, 0.72):
                S.append(capsule(rot, (x, yb + 0.09, m(3.35)), (x, yb, m(2.1)), 0.4, (40, 42, 46)))
            S.append(board(rot, 0.40, 0.60, yb + 0.012, m(3.9), m(4.7)))
        else:
            S.append(chimney(rot, 0.42, 0.5, m(8.6), m(10.8), (172, 92, 70)))
        S += track_roof(rot, A0, A1, y0 - 0.03, m(4.2), depth=0.13, sheet=(134, 136, 140), post=(60, 64, 68), n=4, drop=0.6)
        return S + apron(rot, y0, y1, STREET, TRACK)
    return model


def ostrava_hall(rot, snow):
    """Ostrava hl.n., the hall: a tall windowless block of silver-grey square metal panels in a thick royal blue frame under a pale slanting roof edge, glazed doors in dark blue below (photo 2025
    Ostrava hlavní nádraží)"""
    BL, SI = (32, 62, 158), (206, 210, 212)
    H, y0, y1 = m(12.0), 0.24, 0.74

    def w(ctx):
        out = flat(SI, 6)(ctx)
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        out = np.where(((np.mod(s, 0.060) < 0.004) | (np.mod(ctx.z, m(1.5)) < 0.3))[:, None], out - 22, out)
        e = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x - 0.04), np.abs(ctx.x - 0.96)), np.minimum(np.abs(ctx.y - y0), np.abs(ctx.y - y1)))
        out = paint(out, wall(ctx) & ((e < 0.030) | (ctx.z > H - m(0.9)) | ((ctx.z > m(3.6)) & (ctx.z < m(4.4)))), BL)
        g = wall(ctx) & (ctx.z < m(3.6))
        return paint(paint(out, g, (56, 74, 96)), g & (np.mod(s, 0.050) < 0.007), BL)

    def brim(p):                                             # the slanting roof edge
        x, y, z = p[0] / TW, p[1] / TW, p[2] / ZW
        t = np.clip((z - H) / m(1.7), 0, 1)
        d = np.maximum(np.abs(x - 0.5) - 0.475 + 0.045 * t, np.maximum(y0 - 0.015 + 0.045 * t - y, y - y1 - 0.015 + 0.045 * t))
        return np.maximum(d * TW * 0.9, np.maximum(H * ZW - p[2], p[2] - (H + m(1.7)) * ZW))
    S = [rot.solid(box(0.04, 0.96, y0, y1, 0, H), mat=w), rot.solid(brim, mat=season_snow(flat((232, 234, 232), 4), snow, 0.6))]
    S.append(board(rot, 0.30, 0.70, y1 + 0.004, m(4.6), m(5.6)))
    S.append(track_board(rot, 0.30, 0.70, y0 - 0.002, m(4.6), m(5.6)))
    return S + apron(rot, y0, y1, (174, 128, 112), TRACK)


def ostrava_office(rot, snow):
    """Ostrava hl.n., the office wing beside the hall: three storeys with even rows of windows, white-grey panels, a flat roof (photo Ostrava station 2026 1)"""
    H, y0, y1 = m(9.6), 0.30, 0.70

    def w(ctx):
        out = flat((222, 222, 218), 5)(ctx)
        f = np.abs(ctx.n[:, 1]) > 0.7
        for a in (0.9, 4.2, 7.2):
            out = paint(out, f & (ctx.z > m(a)) & (ctx.z < m(a + 1.7)) & (np.mod(ctx.x, 0.0625) > 0.018), (82, 96, 110))
        return paint(out, wall(ctx) & (ctx.z > H - m(0.45)), (176, 182, 186))
    S = [rot.solid(box(A0, A1, y0, y1, 0, H), mat=w), flat_roof(rot, A0, A1, y0, y1, H, (134, 132, 128))]
    S += track_roof(rot, A0, A1, y0, m(4.0), depth=0.13, sheet=(150, 116, 92), post=(36, 84, 168), n=4, drop=0.0)
    return S + apron(rot, y0, y1, STREET, TRACK)


def havirov_hall(rot, snow):
    """Havířov, the hall of the 1960s: a high plain block of sand-coloured stone slabs with a band of dark blue glass under the roof, a white pergola before it (photo Havířov, nová staniční budova
    01)"""
    SA, H, y0, y1 = (222, 196, 154), m(10.0), 0.26, 0.72

    def w(ctx):
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        k = np.mod(np.floor(s / 0.050) * 5 + np.floor(ctx.z / m(1.2)) * 7, 9)
        out = flat(SA, 5)(ctx) + (k[:, None] - 4) * 3
        out = np.where(((np.mod(s, 0.050) < 0.004) | (np.mod(ctx.z, m(1.2)) < 0.3))[:, None], out - 18, out)
        g = wall(ctx) & (ctx.z > m(7.6)) & (ctx.z < m(9.3))
        out = paint(paint(out, g, (36, 62, 112)), g & (np.mod(s, 0.050) < 0.008), (206, 208, 208))
        return paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (ctx.z < m(3.0)) & (np.abs(ctx.x - 0.5) < 0.30) & (np.mod(ctx.x, 0.060) > 0.008), (70, 84, 96))
    S = [rot.solid(box(0.05, 0.95, y0, y1, 0, H), mat=w), gutter(rot, 0.05, 0.95, y0, y1, H, m(0.35), (234, 230, 220)), flat_roof(rot, 0.05, 0.95, y0, y1, H + m(0.3), (150, 146, 140))]
    S.append(rot.solid(box(0.14, 0.86, y1, y1 + 0.13, m(3.3), m(3.6)), (240, 240, 238), snow=True))
    for x in row(5, 0.14, 0.86):
        S.append(rot.solid(box(x - 0.007, x + 0.007, y1 + 0.110, y1 + 0.124, 0, m(3.3)), (232, 232, 230)))
    S.append(board(rot, 0.38, 0.62, y1 + 0.004, m(4.2), m(5.1)))
    return S + apron(rot, y0, y1, (206, 192, 166), TRACK)


def havirov_wing(rot, snow):
    """Havířov, the new long two-storey wing: light grey-beige with two even rows of dark square windows"""
    H, y0, y1 = m(7.2), 0.30, 0.70

    def w(ctx):
        out = flat((218, 210, 196), 5)(ctx)
        f = np.abs(ctx.n[:, 1]) > 0.7
        for a in (1.0, 4.4):
            out = paint(out, f & (ctx.z > m(a)) & (ctx.z < m(a + 1.6)) & (np.mod(ctx.x, 0.0833) > 0.026), (52, 58, 68))
        return out
    S = [rot.solid(box(A0, A1, y0, y1, 0, H), mat=w), gutter(rot, A0, A1, y0, y1, H, m(0.3), (232, 226, 214)), flat_roof(rot, A0, A1, y0, y1, H + m(0.25), (150, 146, 140))]
    return S + apron(rot, y0, y1, STREET, TRACK)


def opava_zapad(rot, snow):
    """Opava západ, freshly repaired: the upper floor pale cream, the ground floor warm ochre with round-headed dark grey doors and windows, a dark grey roof, the lean-to veranda on slim white iron
    posts (photo Opava západ, nádraží)"""
    C, O, H, y0, y1 = (244, 236, 210), (226, 164, 72), m(7.4), 0.34, 0.68
    D = (72, 76, 82)
    S = block(rot, snow, 0.08, 0.92, y0, y1, H, C, sheet_metal((92, 96, 102)), trim=(252, 248, 232), glass=(88, 108, 140), floors=((m(4.6), m(6.3)),), n=6, nside=2, w=0.042, socle=(150, 142, 132), socle_z=m(0.4), bands=((m(0.4), m(3.7), O), (m(3.7), m(4.0), (252, 240, 206))),
              shape="hip", rise=m(1.8), ridge=0.5, over=0.03, cornice=(252, 248, 232), extra=chain(arches(row(6, 0.08, 0.92), 0.052, m(0.5), m(2.3), D, (244, 200, 124), 1), arches(row(6, 0.08, 0.92), 0.052, m(0.5), m(2.3), D, (244, 200, 124), -1)))
    S += track_roof(rot, 0.03, 0.97, y0, m(4.1), depth=0.19, sheet=(112, 100, 92), post=(236, 238, 236), n=6, drop=0.9)
    S.append(track_board(rot, 0.40, 0.62, y0 - 0.06, m(3.9), m(4.7)))
    return S + apron(rot, y0, y1, STREET, TRACK)


def novy_jicin(rot, snow):
    """Nový Jičín město: pale cream-green plaster with ochre corner strips and cornices, brown windows, brick chimneys, a raised slate mansard piece with a railing in the middle, the black sheet
    canopy on dark carved timber posts (photo Nový Jičín město staniční budova (březen 2024))"""
    C, O, H, y0, y1 = (228, 232, 206), (228, 176, 96), m(7.6), 0.34, 0.68
    S = block(rot, snow, 0.04, 0.96, y0, y1, H, C, SLATE, trim=(240, 238, 218), glass=(112, 82, 62), floors=((m(0.8), m(2.7)), (m(4.6), m(6.2))), n=7, nside=2, w=0.040, socle=(176, 150, 116), socle_z=m(0.4), bands=((m(3.7), m(4.0), O), (H - m(0.5), H, O)), shape=None,
              cornice=O, extra=corners(0.04, 0.96, O, 0.020, ya=y0, yb=y1))
    S.append(roof_solid(rot, snow, 0.02, 0.98, y0 - 0.02, y1 + 0.02, H, m(1.3), SLATE, True, True, 0.10))
    S.append(rot.solid(box(0.34, 0.66, 0.42, 0.60, H, H + m(2.6)), mat=season_snow(SLATE, snow, 0.5)))
    for x in (0.16, 0.30, 0.70, 0.84):
        S.append(chimney(rot, x, 0.51, m(8.4), m(10.6), (176, 92, 70)))
    for y in (0.42, 0.60):
        S.append(rot.solid(box(0.34, 0.66, y - 0.002, y + 0.002, H + m(2.6), H + m(3.4)), (112, 112, 112)))
    S += track_roof(rot, 0.02, 0.98, y0, m(4.1), depth=0.18, sheet=(52, 54, 58), post=(84, 58, 46), n=6, drop=0.4)
    S.append(track_board(rot, 0.40, 0.62, y0 - 0.182, m(3.4), m(4.2)))
    return S + apron(rot, y0, y1, STREET, (196, 196, 192))


def _krnov(tall):
    def model(rot, snow):
        """Krnov: long and low, white plaster with brown brick panels below the windows, reddish window frames, almost flat roof; one two-storey block with a hipped dark roof and the blue board; along the
        tracks a lean-to roof on white lattice girders and thin white posts (photo Železniční stanice Krnov)"""
        W, H, y0, y1 = (240, 240, 236), m(4.4), 0.34, 0.70

        def w(ctx):
            out = flat(W, 4)(ctx)
            f = np.abs(ctx.n[:, 1]) > 0.7
            u = np.mod(ctx.x, 0.125)
            out = np.where((f & (u > 0.030) & (u < 0.098) & (ctx.z < m(1.1)))[:, None], bricks((136, 92, 72))(ctx, np.tile(np.array((136, 92, 72), float), (ctx.z.size, 1))), out)
            out = paint(out, f & (u > 0.030) & (u < 0.098) & (ctx.z > m(1.1)) & (ctx.z < m(2.9)), (168, 88, 74))
            return paint(out, f & (u > 0.036) & (u < 0.092) & (np.abs(u - 0.064) > 0.003) & (ctx.z > m(1.25)) & (ctx.z < m(2.75)), (92, 106, 118))
        S = [rot.solid(box(A0, A1, y0, y1, 0, H), mat=w), gutter(rot, A0, A1, y0 - 0.012, y1 + 0.012, H, m(0.3), (150, 146, 142)), flat_roof(rot, A0, A1, y0, y1, H + m(0.25), (128, 124, 120))]
        if tall:
            S += block(rot, snow, 0.20, 0.80, y0 + 0.01, y1 - 0.01, m(7.6), W, SLATE, trim=(222, 222, 218), glass=PANE, floors=((m(5.0), m(6.5)),), n=4, nside=2, w=0.050, shape="hip", rise=m(2.2), ridge=0.3, over=0.03)
            S.append(track_board(rot, 0.37, 0.63, y0 - 0.182, m(3.6), m(4.4)))
        S += track_roof(rot, A0, A1, y0, m(4.0), depth=0.18, sheet=(150, 154, 156), post=(238, 240, 240), n=5, drop=0.6)

        def lattice(ctx):
            on = (np.abs(np.mod(ctx.x, 0.060) - 0.030 - (ctx.z - m(3.3)) * 0.010) < 0.006) | (np.abs(ctx.z - m(3.75)) < 0.4) | (np.abs(ctx.z - m(3.05)) < 0.4)
            return np.where(on[:, None], np.array((240, 242, 242), float), np.array((168, 172, 172), float))
        S.append(rot.solid(box(A0, A1, y0 - 0.172, y0 - 0.167, m(2.95), m(3.8)), mat=lattice))
        return S + apron(rot, y0, y1, STREET, TRACK)
    return model


MODELS = {
    "msk_svinov_old": svinov_old, "msk_svinov_glass": svinov_glass, "msk_svinov_brick": svinov_brick,
    "msk_frydek_pavilion": frydek_pavilion, "msk_frydek_middle": frydek_middle, "msk_frydek_low": frydek_low,
    "msk_opava_main": _opava(A0, A1, m(11.6), 3, 6, (False, False), canopy=True), "msk_opava_side_l": _opava(0.10, A1, m(8.0), 2, 5, (True, False)),
    "msk_opava_side_r": _opava(A0, 0.90, m(8.0), 2, 5, (False, True)),
    "msk_opava_low_l": _opava(0.06, A1, m(4.5), 1, 4, (True, False)), "msk_opava_low_r": _opava(A0, 0.94, m(4.5), 1, 4, (False, True)),
    "msk_stred_house": stred_house, "msk_stred_wing": stred_wing,
    "msk_vitkovice_hall": vitkovice_hall, "msk_vitkovice_wing": vitkovice_wing, "msk_vitkovice_bridge": vitkovice_bridge, "msk_tesin_pavilion": tesin_pavilion, "msk_tesin_low": tesin_low,
    "msk_suchdol_house": suchdol_house, "msk_suchdol_hall": suchdol_hall, "msk_suchdol_block": suchdol_block,
    "msk_bohumin_front": bohumin_front, "msk_bohumin_wing": bohumin_wing, "msk_bohumin_pavilion": bohumin_pavilion,
    "msk_karvina_hall": karvina_hall, "msk_karvina_wing": karvina_wing, "msk_studenka_middle": studenka_middle, "msk_studenka_wing": studenka_wing,
    "msk_bruntal_middle": _bruntal("middle"), "msk_bruntal_wing": _bruntal("wing"), "msk_ostrava_hall": ostrava_hall, "msk_ostrava_office": ostrava_office,
    "msk_havirov_hall": havirov_hall, "msk_havirov_wing": havirov_wing, "msk_opava_zapad": opava_zapad, "msk_novy_jicin": novy_jicin,
    "msk_krnov_tall": _krnov(True), "msk_krnov_low": _krnov(False),
}

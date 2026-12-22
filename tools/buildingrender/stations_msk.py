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


MODELS = {
    "msk_svinov_old": svinov_old, "msk_svinov_glass": svinov_glass, "msk_svinov_brick": svinov_brick,
    "msk_frydek_pavilion": frydek_pavilion, "msk_frydek_middle": frydek_middle, "msk_frydek_low": frydek_low,
    "msk_opava_main": _opava(A0, A1, m(11.6), 3, 6, (False, False), canopy=True), "msk_opava_side_l": _opava(0.10, A1, m(8.0), 2, 5, (True, False)),
    "msk_opava_side_r": _opava(A0, 0.90, m(8.0), 2, 5, (False, True)),
    "msk_opava_low_l": _opava(0.06, A1, m(4.5), 1, 4, (True, False)), "msk_opava_low_r": _opava(A0, 0.94, m(4.5), 1, 4, (False, True)),
    "msk_stred_house": stred_house, "msk_stred_wing": stred_wing,
}

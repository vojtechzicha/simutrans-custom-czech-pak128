"""Parts shared by the station buildings of Prague and the Středočeský kraj
(stations_praha.py, stations_stc.py), on the renderer and helpers of village.py and
stations.py: the frame is theirs (x east, y south, street front at large y, tracks at small
y, heights in px at 4 px per metre).
"""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box, sd_capsule, sd_cyl_z
from stations import box, gutter, row
from village import Facade, gable_prism, gable_roof, hip_prism, m, paving, season_snow

SIGN = (31, 63, 148)


def seen(ctx, face="S"):
    """hit points on the wall that looks to `face`"""
    n = ctx.n
    return {"S": n[:, 1] > 0.7, "N": n[:, 1] < -0.7, "E": n[:, 0] > 0.7, "W": n[:, 0] < -0.7}[face]


def paint(out, on, color):
    return np.where(on[:, None], np.array(color, float), out)


def clock(ctx, out, xc, zc, r, face="S", dial=(248, 248, 244), rim=(70, 70, 74), axis="x"):
    """a round clock of r world px painted on a wall"""
    s = (ctx.x if axis == "x" else ctx.y) - xc
    d = np.hypot(s * TW, (ctx.z - zc) * ZW)
    f = seen(ctx, face)
    out = paint(out, f & (d < r), rim)
    out = paint(out, f & (d < r - 0.8), dial)
    hand = f & (d < r - 1.5) & ((np.abs(s * TW) < 0.5) & (ctx.z > zc) | (np.abs(ctx.z - zc) < 0.4) & (s > 0))
    return paint(out, hand, (34, 34, 38))


def board(rot, x0, x1, y, z0, z1, bg=SIGN, fg=(242, 242, 242), pitch=0.026, t=0.008, lit=False):
    """a name board on the street front: a row of letters"""
    def mat(ctx):
        on = (np.abs(ctx.z - (z0 + z1) / 2) < (z1 - z0) * 0.30) & (ctx.x > x0 + 0.012) & (ctx.x < x1 - 0.012) & (np.mod(ctx.x - x0, pitch) < pitch * 0.68)
        return paint(np.broadcast_to(np.array(bg, float), (ctx.z.size, 3)).copy(), on & (np.abs(ctx.n[:, 1]) > 0.7), fg)
    return rot.solid(box(x0, x1, y, y + t, z0, z1), mat=mat)


def letters(rot, x0, x1, y, z0, z1, color, pitch=0.034, duty=0.66):
    """free-standing letters on a roof's edge"""
    def f(p):
        d = sd_box(p, (x0, y - 0.004, z0), (x1, y + 0.004, z1))
        u = np.mod(p[0] / TW - x0, pitch)
        return np.maximum(d, (u - pitch * duty) * TW)
    return rot.solid(f, color)


def track_roof(rot, x0, x1, y0, z, depth=0.13, sheet=(120, 122, 124), post=(70, 74, 76), n=5, t=1.0, drop=1.2):
    """the lean-to roof over the platform on the track side"""
    def slab(p):
        yy = p[1] / TW
        k = np.clip((y0 - yy) / depth, 0, 1)
        d = sd_box(p, (x0, y0 - depth, z - drop - t), (x1, y0, z + t))
        zz = p[2] / ZW
        return np.maximum(d, np.maximum(zz - (z - drop * k + t / 2), (z - drop * k - t / 2) - zz) * 0.8)
    S = [rot.solid(slab, sheet, snow=True)]
    for x in row(n, x0, x1):
        S.append(rot.solid(lambda p, x=x: sd_cyl_z(p, x, y0 - depth + 0.012, 0.006, 0, z - drop), post))
    return S


def apron(rot, y0, y1, street=(168, 162, 152), track=(172, 168, 160)):
    """the paving in front of and behind a building"""
    return [paving(rot, 0, 1, y1, 1, street, 0.045), paving(rot, 0, 1, 0, y0, track, 0.045)]


def block(rot, snow, x0, x1, y0, y1, H, wall, roof, trim=(246, 242, 230), glass=(74, 86, 100), floors=(), n=3, xs=None, w=0.05,
          nside=2, socle=None, socle_z=0.0, bands=(), shape="x", rise=None, over=0.022, ridge=0.4, frame=0.009, doors=(), door=(70, 50, 42),
          extra=None, gable=None, mullion=0.004, back=True, cornice=None, noise=5.0):
    """One plastered block with rows of framed windows and its roof.

    floors: (z0, z1) of each window row, n windows per row (or their centres xs), nside on the
    ends; shape: roof 'x' (ridge along the building), 'y' (a cross gable, whose triangle takes
    the wall or `gable(ctx, out)`), 'hip', 'flat' or None; extra(ctx, out) paints on the walls last."""
    xs = row(n, x0, x1) if xs is None else xs
    op = [("S", c - w / 2, c + w / 2, a, b, "window") for c in xs for a, b in floors]
    if back:
        op += [("N",) + o[1:] for o in op]
    op += [(f, c - w / 2, c + w / 2, a, b, "window") for f in "EW" for c in row(nside, y0, y1) for a, b in floors]
    op += [("S", c - dw / 2, c + dw / 2, 0, dz, "door") for c, dw, dz in doors]
    fac = Facade(wall, op, {"window": glass, "door": door, "frame": trim}, socle=socle, socle_z=socle_z, bands=bands, framed=("window",),
                 frame=frame, frame_z=m(0.22), mullion=mullion, noise=noise)
    mat = fac if extra is None else (lambda ctx: extra(ctx, fac(ctx)))
    S = [rot.solid(box(x0, x1, y0, y1, 0, H), mat=mat)]
    if cornice is not None:
        S.append(gutter(rot, x0 - 0.012, x1 + 0.012, y0 - 0.012, y1 + 0.012, H - m(0.3), m(0.35), cornice))
    rmat = season_snow(roof, snow, 0.5)
    rise = m(2.2) if rise is None else rise
    if shape == "x":
        S.append(rot.solid(gable_prism(x0 - over, x1 + over, y0 - over, y1 + over, H, H + rise, "x"), mat=rmat))
    elif shape == "hip":
        S.append(rot.solid(hip_prism(x0 - over, x1 + over, y0 - over, y1 + over, H, H + rise, ridge * (x1 - x0)), mat=rmat))
    elif shape == "y":
        def tri(ctx):
            out = np.array(wall, float) + (ctx.n1[:, None] - 0.5) * noise
            return out if gable is None else gable(ctx, out)
        S.append(rot.solid(gable_prism(x0, x1, y0, y1, H - 0.2, H + rise - 0.6, "y"), mat=tri))
        S.append(rot.solid(gable_roof(x0 - over, x1 + over, y0 - over, y1 + over, H - rise * over / ((x1 - x0) / 2), H + rise + 1.0, 1.6, "y"),
                           mat=rmat))
    elif shape == "flat":
        S.append(gutter(rot, x0 - 0.008, x1 + 0.008, y0 - 0.008, y1 + 0.008, H, m(0.35), trim))
        S.append(rot.solid(box(x0 + 0.014, x1 - 0.014, y0 + 0.014, y1 - 0.014, H + m(0.35), H + m(0.35) + 0.5), mat=rmat))
    return S


def chimney(rot, x, y, z0, z1, color=(178, 112, 88), w=0.016):
    return rot.solid(box(x - w, x + w, y - w * 0.8, y + w * 0.8, z0, z1), color, snow=True)


def rusticate(x0, x1, color, w=0.018, pitch=m(0.9), axis="x"):
    """stone quoins up the corners of a front"""
    def f(ctx, out):
        on = (np.abs(ctx.n[:, 2]) < 0.5) & (np.mod(ctx.z, pitch) < pitch * 0.72)
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, np.nan)
        near = np.zeros(ctx.z.size, bool)
        for e in (x0, x1):
            near |= np.abs(s - e) < w
        return paint(out, on & near, color)
    return f


def capsule(rot, p0, p1, r, color):
    return rot.solid(lambda p: sd_capsule(p, p0, p1, r), color)

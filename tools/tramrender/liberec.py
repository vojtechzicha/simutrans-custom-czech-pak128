"""The trams of Liberec (Dopravní podnik měst Liberce a Jablonce nad Nisou), after the list of the Liberecký timetable session of 28 December 2026.

The paint, off Wikimedia Commons photographs of 2022-26 ("Trams in Liberec (9).jpg" car 31, "L08 408 Haltestelle Fügnerová, ET 62.jpg", "L08 393 Haltestelle Rybníček,
ET 35.jpg", "Liberec tram 2022 1.jpg" car 48, "Trams in Liberec (8).jpg" car 67): white, a sea green roof edge, window frames and foot, a white line over the windows, a thin
orange-yellow line over the green foot that steps down along the low middle part, orange-yellow doors and pantograph.

T3R.PV and T3M.04 are Lubak91's T3 as the VZ Olomouc T3R.P sheet draws it, T3R.PLF and T3R.SLF the low-floor T3 of the VZ Prague sheet (TommPa9's Vario body with Lubak91's
ends); the T3R.SLF takes the single-arm pantograph of the VZ Plzeň sheet, which has the same body. Every pixel keeps its place, only the zones change colour.

    python tools/tramrender/liberec.py"""
from pathlib import Path

import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parents[2]
TRAM = REPO / "vehicle-tram"
BG = (231, 255, 255)
GREEN, WHITE, ORANGE = (0x0E, 0x7E, 0x60), (0xF2, 0xF4, 0xF2), (0xF2, 0xA2, 0x1E)
GLASS = {(0x4D, 0x4D, 0x4D), (0x57, 0x65, 0x6F), (0x8E, 0x7F, 0x67)}
SPECIAL = {(0x6B, 0x6B, 0x6B), (0x9B, 0x9B, 0x9B), (0x4D, 0x4D, 0x4D), (0x57, 0x65, 0x6F)}
# which columns of each view's body show the end face: views n and s are all face, in the diagonal ones it is the low end
FACE = {0: "right", 1: "all", 2: "left", 3: None, 4: "right", 5: "all", 6: "left", 7: None}


def mul(c, k):
    r = tuple(int(max(0, min(255, round(v * k)))) for v in c)
    return tuple(v + 1 for v in r) if r in SPECIAL else r


def tiles(path):
    im = np.array(Image.open(path).convert("RGB"))[:128]
    return [im[:, c * 128:c * 128 + 128].copy() for c in range(8)]


def near(mask, x, y, r=1):
    return mask[max(0, y - r):y + r + 1, max(0, x - r):x + r + 1].any()


def face_cols(t, c, width):
    xs = np.where((t[84:] != BG).any(2).any(0))[0]
    f = FACE[c]
    if f == "all":
        return set(range(128))
    return set() if f is None else set(range(xs[0], xs[0] + width)) if f == "left" else set(range(xs[-1] - width + 1, xs[-1] + 1))


def white_over_windows(t, out, c, frame, glass, face):
    """the last frame pixel over the windows, in each column that ends in glass; a straight line per view, so the pillars get it too"""
    pts = []
    for x in range(128):
        col = [tuple(v) for v in t[:, x]]
        for y in range(1, 127):
            if frame[y, x] and glass[y + 1, x] and not glass[:y, x].any():
                pts.append((x, y))
                break
    pts = [(x, y) for x, y in pts if x not in face]
    if not pts:
        return
    s = {0: 0.5, 2: -0.5, 4: 0.5, 6: -0.5}.get(c, 0.0)
    b = np.median([y - s * x for x, y in pts])
    for x in range(128):
        y = int(np.floor(s * x + b + 0.5))
        dark = tuple(out[y, x]) in ((0x28, 0x28, 0x28), (0x11, 0x11, 0x11)) and frame[y - 1, x - 1:x + 2].any()
        if x not in face and (frame[y, x] and tuple(out[y, x]) == GREEN or dark):
            out[y, x] = WHITE


def t3(path):
    """the high-floor T3 on the Olomouc sheet: red = frames and roof edge, white = belt, blue = foot"""
    res = []
    for c, t in enumerate(tiles(path)):
        out = t.copy()
        is_ = lambda *cs: np.any([(t == k).all(2) for k in cs], axis=0)
        red, belt, foot = is_((0xED, 0x1C, 0x24)), is_((0xFF, 0xFF, 0xFF), (0xC3, 0xC3, 0xC3)), is_((0x2F, 0x36, 0x99))
        glass = is_(*GLASS)
        door = is_((0x9C, 0x9C, 0x9C))
        face = face_cols(t, c, 14)
        f = t.astype(int)
        belt |= ~red & (f[..., 0] > 0xC0) & (f[..., 1] < 0x50) & (f[..., 2] < 0x60) & (np.arange(128) > -1) & np.array([x not in face for x in range(128)]) & (c in (3, 7))
        for y in range(1, 127):
            for x in range(128):
                if red[y, x]:
                    side = near(door, x, y) and c not in (1, 5)
                    out[y, x] = ORANGE if side and not (c in (3, 7) and y < 85) else GREEN
                elif foot[y, x]:
                    out[y, x] = GREEN
                elif belt[y, x]:
                    under = foot[y + 1, x] or (not belt[y + 1, x] and not red[y + 1, x] and not door[y + 1, x])
                    out[y, x] = ORANGE if under and x not in face else WHITE
        for y, x in zip(*np.where(is_((0x9C, 0x9C, 0x9C)))):
            out[y, x] = mul(ORANGE, 0.86)
        white_over_windows(t, out, c, red, glass | door, face)
        res.append(out)
    return res


PANTO = [(0xB0, 0x8E, 0x12), (0xC0, 0x9E, 0x16), (0xD2, 0xB0, 0x1E)]


def low(path):
    """the low-floor T3 on the Prague red-cream sheet: cream = frames, roof edge and foot, red = belt"""
    res = []
    for c, t in enumerate(tiles(path)):
        out, f = t.copy(), t.astype(int)
        r, g, b = f[..., 0], f[..., 1], f[..., 2]
        bg = (t == BG).all(2)
        red = ~bg & (r > 0x80) & (g < 0x90) & (b < 0x90) & (r - g > 0x50) & (r - b > 0x40) & ~(t == (0xFF, 0x21, 0x1D)).all(2) & (g < b + 0x20)
        pan = np.any([(t == k).all(2) for k in PANTO], axis=0)
        lamp = np.any([(t == k).all(2) for k in ((0xF0, 0xA0, 0x18), (0xFF, 0x21, 0x1D), (0xFF, 0xFF, 0x53))], axis=0)
        cream = ~bg & ~pan & ~lamp & (r - b > 0x14) & (r > 0x70) & (g > r * 0.86)
        doors = np.any([(t == k).all(2) for k in ((0xF5, 0xE6, 0xB0), (0xAF, 0xA6, 0x7F), (0xD2, 0xC8, 0x97), (0xFF, 0xF2, 0xB8))], axis=0)
        glass = np.any([(t == k).all(2) for k in GLASS], axis=0)
        face = face_cols(t, c, 13)
        for y in range(1, 127):
            for x in range(1, 127):
                if red[y, x]:
                    ends = cream[y + 1, x] and not glass[y + 2, x] or bg[y + 1, x]
                    out[y, x] = ORANGE if ends and x not in face and y > 78 else mul(WHITE, 1.0 if r[y, x] > 0xA0 else 0.93)
                elif cream[y, x]:
                    mid = c not in (1, 5) and x not in face and (doors[y, x] or ((t[y, x] == (0xCC, 0xC0, 0x93)).all() and glass[y, x - 1] and glass[y, x + 1]))
                    out[y, x] = ORANGE if mid else GREEN if x not in face or c not in (0, 2, 4, 6) or y > 0 else WHITE
                elif pan[y, x]:
                    out[y, x] = mul((0xE6, 0x92, 0x1A), {0xB0: 0.86, 0xC0: 0.94, 0xD2: 1.04}[int(r[y, x])])
        white_over_windows(t, out, c, cream, glass, face)
        res.append(out)
    return res


def single_arm(rows, prague, plzen):
    """the single-arm pantograph of the Plzeň sheet instead of the diamond: same body, same places"""
    A, B = tiles(prague), tiles(plzen)
    for c, out in enumerate(rows):
        a, p = A[c], B[c]
        ma, mp = (a[84:] != BG).any(2), (p != BG).any(2)
        dy, dx = max(((j, i) for j in range(-3, 4) for i in range(-12, 13)), key=lambda q: (np.roll(np.roll(mp, q[0], 0), q[1], 1)[84:] == ma).sum() - abs(q[0]) - abs(q[1]) * 0.1)
        p = np.roll(np.roll(p, dy, 0), dx, 1)
        pan = np.any([(a == k).all(2) for k in PANTO + [(0x26, 0x26, 0x26)]], axis=0)
        roof = {(0xF2, 0xBD, 0x00): (0x5E, 0x5E, 0x5E), (0xD7, 0xA8, 0x00): (0x55, 0x55, 0x55), (0xBD, 0x94, 0x00): (0x49, 0x49, 0x49), (0x91, 0x71, 0x00): (0x3E, 0x3E, 0x3E)}
        for y, x in zip(*np.where(pan)):
            if y > 88:
                continue
            k = tuple(int(v) for v in p[y, x])
            out[y, x] = BG if k == BG else roof.get(k, (0x26, 0x26, 0x26) if max(k) < 0x60 else (0xE6, 0x92, 0x1A))
        q = p.astype(int)
        arm = ((q[..., 0] - q[..., 2]) > 0xA0) & (abs(q[..., 0] - q[..., 1]) < 0x10) & (q[..., 1] > 0xBC)
        top = (p == 0).all(2)
        ys = np.where(arm)[0]
        for y, x in zip(*np.where(arm | (top & (np.arange(128)[:, None] <= ys.max())))):
            if arm[y, x] or near(arm, x, y, 3) or tuple(a[y, x]) == BG:
                out[y, x] = (0xE6, 0x92, 0x1A) if arm[y, x] else (0x26, 0x26, 0x26)
    return rows


def save(rows, folder):
    out = TRAM / "dplj" / folder / "sprites" / "dpmljzelenobila.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.hstack(rows).astype(np.uint8)).save(out)
    print("wrote", out.relative_to(REPO))


def main():
    olomouc = TRAM / "dpmo/tatra_t3rp/sprites/dpmobilomodrocervena.png"
    prague, plzen = TRAM / "dpp/t3r_plf/sprites/dppcervenokremova.png", TRAM / "pmdp/t3r_plf/sprites/pmdpzlutosedobila.png"
    save(t3(olomouc), "t3r_pv")
    save(t3(olomouc), "t3m_04")
    save(low(prague), "t3r_plf")
    save(single_arm(low(prague), prague, plzen), "t3r_slf")


if __name__ == "__main__":
    main()

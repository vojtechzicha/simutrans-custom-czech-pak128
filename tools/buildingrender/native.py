"""Village halls made from native pak128.cs houses: the house as drawn, with the
bell turret of village.py on its ridge and a flag pole in the garden.

The base is frozen in src/ in the pak's own placement (one 128 px tile per
view, as tools/pak_extract.py decodes the IMG nodes in pak order; buildings
have no image offset, so these are also source coordinates). The native view
order of building.ObytnyDum (Cvejnas) is E, N, W, S for the front with the
door, so our layout L (S, E, N, W) takes native view VIEW[L]; the cycle keeps
"layout L + 1 is L turned a quarter anticlockwise". RIDGE is the ridge
midpoint of each native view, read off the drawing. The native house has no
snow image, so neither has the hall: the sheet's snow rows stay empty and the
engine shows the summer image.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image

import core
import village
from village import m, sd_box, sd_cyl_z, flat, season_snow

SRC = Path(__file__).resolve().parent / "src"
TILE = core.TILE
KEY = core.KEY


def turret(rot, snow):
    """The turret of village.old_hall on its own, its foot at the tile centre."""
    tx = ty = 0.5
    th, zt1 = 0.02, m(2.6)
    pal = village.OLD
    return [rot.solid(lambda p: sd_box(p, (tx - th, ty - th, 0), (tx + th, ty + th, zt1)),
                      mat=village.turret_mat(pal, tx, ty, th, zt1)),
            rot.solid(village.pyramid(tx, ty, th + 0.009, zt1, zt1 + m(2.1)), mat=season_snow(flat(pal["cap"], 6), snow, 0.4)),
            rot.solid(lambda p: sd_cyl_z(p, tx, ty, 0.004, zt1 + m(1.9), zt1 + m(3.0)), (200, 160, 50)),
            rot.solid(lambda p: sd_box(p, (tx - 0.008, ty - 0.003, zt1 + m(2.5)), (tx + 0.008, ty + 0.003, zt1 + m(2.75))),
                      (200, 160, 50))]


def pole(rot, snow):
    return village.flagpole(rot, 0.5, 0.5, m(8.0))


def prop(fn, layout):
    """A prop rendered with its foot at the tile centre, screen (64, 96)."""
    res = core.render(fn(village.Rot(layout), False), core.Tile(1), "back", seed=3)
    a = np.array(core.to_image(res))
    a[..., 3] = np.where((a[..., 0] == KEY[0]) & (a[..., 1] == KEY[1]) & (a[..., 2] == KEY[2]), 0, a[..., 3])
    return Image.fromarray(a)


class NativeHall:
    def __init__(self, src, view, ridge, pole_at, turret_drop=3):
        self.src, self.view, self.ridge, self.pole_at, self.drop = src, view, ridge, pole_at, turret_drop

    def sheet(self):
        base = Image.open(SRC / self.src).convert("RGB")
        sheet = Image.new("RGBA", (TILE, TILE * 8), (*KEY, 255))
        for layout in range(4):
            v = self.view[layout]
            a = np.array(base.crop((v * TILE, 0, (v + 1) * TILE, TILE)).convert("RGBA"))
            a[..., 3] = np.where((a[..., 0] == KEY[0]) & (a[..., 1] == KEY[1]) & (a[..., 2] == KEY[2]), 0, 255)
            cell = Image.new("RGBA", (TILE, TILE), (0, 0, 0, 0))
            cell.alpha_composite(Image.fromarray(a))
            px, py = self.pole_at
            cell.alpha_composite(prop(pole, layout), (px - 64, py - 96))
            rx, ry = self.ridge[v]
            cell.alpha_composite(prop(turret, layout), (rx - 64, ry + self.drop - 96))
            out = Image.new("RGBA", (TILE, TILE), (*KEY, 255))
            out.alpha_composite(cell)
            sheet.paste(out, (0, layout * TILE))
        return sheet


OBYTNY = NativeHall("obytnydum.png", view={0: 3, 1: 0, 2: 1, 3: 2},
                    ridge={0: (35, 51), 1: (60, 67), 2: (91, 56), 3: (64, 39)}, pole_at=(36, 104))

SHEETS = {"obytny": OBYTNY}

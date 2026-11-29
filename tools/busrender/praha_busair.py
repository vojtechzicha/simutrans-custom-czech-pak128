"""BusAir, Dinarica's airport bus (VZ-Praha): the MAN Lion's Regio in red.

    python tools/busrender/praha_busair.py [--yaml] [--preview DIR]

BusAir, from 26 Oct 2026: Praha hlavní nádraží (Opletalova while the
magistrála is closed) - Hradčanská - Letiště Václava Havla, 8 trips each
way from 6:00 to 21:00, 125 Kč, outside PID; officially a line from Český
Krumlov, which the buses run in full twice a week (zdopravy.cz 2026-10-25,
busportal.cz 2026-10-26, ekonomickydenik.cz 2026-10-26). Operator Dinarica.
Two buses cover it, one in service and one spare. The one on every photo is
the MAN Lion's Regio 8M5 2240, bought "primarily for the airport line", 52
seats with arm rests and seat belts, air conditioning.

It runs in plain red (photos Dinarica on zdopravy.cz and busportal.cz, left
side and front; ekonomickydenik.cz, door side at the airport). The pink
BusAir graphic Dinarica published is drawn on a Setra and an Iveco and is
for later ("podle provozních možností"), so it is not modelled.

The body is the first-generation Lion's Regio (2004-2017; the EEV sticker
dates the car to about 2010): 12.25 x 2.55 x 3.40 m, wheelbase 6.12 m,
overhangs 2.78 / 3.35 m (bahnbus.at data sheet). One door: the photos show
none between the axles on either side, only luggage bays. Its signature at
pak128 scale:
- the black windscreen that runs up into a black dome over the cab, the
  black band under it, the MAN letters on the red lower front between the
  corner lamps, the horizontal grille grooves under them;
- the black crescent under the driver's window, tapering back and down;
- the light silver stripe behind the driver's window and behind the front
  door, the full height of the glazing, and the silver belt line under the
  windows;
- the louvres high in the rear corner of the off side.

Positions are REAL metres from the front (x); rows k count up from Z0, as
in iredo_models (one row = 0.238 m).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import iredo_models as M                       # noqa: E402
import iredo_coachmodels as CM                 # noqa: E402
from iredo_models import BLACK, Sh             # noqa: E402
from rj_busmodels import lerp                  # noqa: E402
from rj_buses import row_for                   # noqa: E402
from rj_buscommon import save_rows, preview    # noqa: E402
from iredo import fields, BUS                  # noqa: E402

SILVER = (0xB8, 0xBB, 0xBF)                    # trim (plain, never the special greys)


# ====================================================================== livery
class Cervena(M.Livery):
    """Dinarica's plain red: red body and roof, no decals, no KHK sticker."""
    slug = "cervena"
    sticker = False
    body = (0xD6, 0x22, 0x1E)
    roof = (0xDE, 0x2C, 0x26)
    ac = (0xDE, 0x2C, 0x26)
    seam = (0xA8, 0x18, 0x15)


M.LIVERIES[Cervena.slug] = Cervena


# ====================================================================== body
class LionsRegioFace:
    """MAN Lion's Regio (first generation) front: the windscreen up into the
    black dome, a black band under the glass, the lamps in the corners, the
    MAN letters in the middle, grille grooves below."""

    def front_face(self, v, av, k, d):
        top = self.R_TOP
        if k >= top:
            return Sh(self.lv.roof)
        if k == top - 1:
            return BLACK                                  # the dome over the cab
        if k >= 5:
            if av > self.W2 - 0.07:
                return BLACK
            return M.SCREEN_HI if k == top - 2 else M.SCREEN
        if k == 4:
            return BLACK
        if k == 3:
            if av > self.W2 - 0.42:
                return M.HEAD
            if av < 0.32:
                return Sh(M.CHROME)                       # MAN
            return Sh(self.lv.body)
        if d is not None:
            return Sh(d)
        if k == 2:
            return Sh(self.lv.seam) if av < 0.80 else Sh(self.lv.body)   # grille grooves
        if k == 1:
            return M.PLATE if av < 0.28 else Sh(self.lv.bumper or self.lv.body)
        return Sh(self.lv.bumper or self.lv.seam)


class LionsRegio(LionsRegioFace, CM.CoachBus):
    """MAN Lion's Regio, first generation, 12.25 m, doors 1-0-0."""
    real_len = 12.25
    axles = (2.78, 8.90)
    R_TOP = 13
    R_BAND0 = 7
    BAND = ((0.0, 12.25, 7, 12),)
    DOORS = ((0.30, 1.25, "hf"),)
    WRAP_K0 = 6
    REAR_GLASS = (8, 11)
    AC = (5.0, 8.4)
    AC_H = 0.14
    HATCHES = (3.6, 10.2)
    STRIPE = (1.30, 1.50)          # the silver stripe behind the driver's window / door
    CRESCENT = (1.30, 1.10, 0.40)  # rear edge; front edge at the lowest row, at the sill
    LOUVRE = (0.95, 0.25)          # off-side rear louvres: from L - a to L - b

    def low(self):
        return dict(super().low(), hub_color=(0x9C, 0xA0, 0xA4))   # chrome wheel covers

    def deco(self, x, k, right):
        b0 = self.R_BAND0
        s0, s1 = self.STRIPE
        if s0 <= x < s1 and b0 - 1 <= k < self.R_TOP:
            return Sh(SILVER)
        if k == b0 - 1 and s1 <= x < self.real_len - 0.22:
            return Sh(SILVER)                             # belt line under the windows
        if not right:
            xr, x_lo, x_hi = self.CRESCENT
            if 3 <= k < b0 - 1:
                t = (k - 3) / max(1, b0 - 5)
                if lerp(x_lo, x_hi, t) <= x < xr:
                    return BLACK
            a, b = self.LOUVRE
            L = self.real_len
            if L - a <= x < L - b and b0 - 3 <= k < b0 - 1:
                return Sh(M.GRILLE) if k % 2 else Sh(M.GRILLE_DK)
        return None

    def pillars(self, right):
        return (3.60, 5.70, 7.80, 9.90)

    def markers(self):
        return (2.2, self.axles[0] + 1.6, self.axles[1] - 1.5, self.real_len - 0.45)

    def seams(self, right):
        return (4.40, 5.90, 7.40, 10.30)


# ====================================================================== family
FAMILY = "lions_regio"
TYPE = "Lions_Regio"
NAME = "MAN Lion's Regio"
LIVERIES = [("cervena", "red", "červená", "Dinarica")]
FIELDS = fields(560000, 52, 100, 12, 235, 8, 2005)
NOTE = """MAN Lion's Regio (first generation, 2004-2017), high-floor regional coach,
12.25 x 2.55 x 3.40 m, wheelbase 6.12 m (bahnbus.at data sheet), doors 1-0-0,
52 seats. Dinarica 8M5 2240 (about 2010, EEV), bought for BusAir, the private
airport line Praha hl. n. - Hradčanská - Letiště Václava Havla from 26 Oct
2026 (outside PID), in plain red (photos Dinarica on zdopravy.cz /
busportal.cz, ekonomickydenik.cz). The pink BusAir graphic is announced for
later and not modelled. Power 235 kW (D2066 LOH, the common Regio engine) is
assumed."""


def yaml_text():
    lines = [
        "agency: Praha",
        f'type: "{TYPE}"',
        "# Sprites carry their own lane placement (body footprint on the median of",
        "# native pak128.cs 12 m buses), so no extra shift.",
        "image_offset: [0, 0]",
        "# Windows light up at night only while passengers are aboard.",
        "windows_lit_when_loaded: true",
        "copyright: vojtechzicha",
        "",
        "display:",
        '  agency_en: "Praha"',
        '  agency_cs: "Praha"',
        f'  family_en: "{NAME}"',
        f'  family_cs: "{NAME}"',
        "",
    ]
    lines += ["# " + ln for ln in NOTE.split("\n")]
    lines += [
        "# Sprite: original box-model render (vojtechzicha), model LionsRegio of",
        "# tools/busrender/praha_busair.py on the iredo_coachmodels.py coach body.",
        "# Generated by tools/busrender/praha_busair.py --yaml.",
        "",
        "vehicles:",
        f'  - id: "{TYPE}"',
        f'    display_id: "Lion\'s Regio"',
        f'    role_en: "{BUS[0]}"',
        f'    role_cs: "{BUS[1]}"',
        "    row: 0",
        "    prev: []",
        "    next: []",
        "    fields:",
    ]
    for k, v in FIELDS.items():
        lines.append(f"      {k}: {v}")
    lines += ["", "liveries:"]
    for slug, en, cs, ops in LIVERIES:
        lines += [f"  - color: {slug}",
                  f'    name_en: "{en} · {ops}"',
                  f'    name_cs: "{cs} · {ops}"']
    return "\n".join(lines) + "\n"


def main(argv):
    prev = None
    if "--preview" in argv:
        i = argv.index("--preview")
        prev = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    d = os.path.join(REPO, "vehicle-bus", "praha", FAMILY)
    os.makedirs(os.path.join(d, "sprites"), exist_ok=True)
    rows_all = []
    for slug, *_ in LIVERIES:
        rows = [row_for(LionsRegio, slug)]
        rows_all += rows
        save_rows(rows, os.path.join(d, "sprites", f"{slug}.png"))
    if "--yaml" in argv:
        with open(os.path.join(d, "family.yaml"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(yaml_text())
    print("wrote", FAMILY, [s for s, *_ in LIVERIES])
    if prev:
        os.makedirs(prev, exist_ok=True)
        preview(rows_all, os.path.join(prev, f"{FAMILY}.png"), z=4)


if __name__ == "__main__":
    main(sys.argv[1:])

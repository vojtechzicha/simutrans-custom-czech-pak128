"""The paints of the Liberecký kraj (28 December 2026, after the vehicle list of the Liberecký timetable session, registers/LBK/2026-12-28/order_art_vehicles.md and vehicle_photos.md):
the town buses of Liberec, listed in more_towns.py, and the single regional buses that had no object yet, listed in idsjmk.py (their paints by the words of the bus register, no
photographs seen). The photographs are named at each paint; those of the operators and of the press were looked at only."""
from __future__ import annotations

import iredo_models as M
import jmk_coaches as JC
import sor_town as ST

WHITE, ROOFW, BLACK, SILVER, AMBER, LEDG = ST.WHITE, ST.ROOFW, ST.BLACK, ST.SILVER, ST.AMBER, ST.LEDG
GREEN, GREEN_ROOF, ORANGE = (0x10, 0x82, 0x62), (0x18, 0x92, 0x70), (0xF0, 0xA0, 0x20)

# Dopravní podnik měst Liberce a Jablonce nad Nisou: white, along the side an orange-yellow band over a green foot. The older buses with a white nose, orange-yellow under the lamps, and a thin green line under
# the roof (Commons "Iveco Urbanway 12M CNG ev.č. 535, Liberec.jpg", "Iveco Urbanway ev.č. 535, Liberec (2).jpg", "Liberec, Fügnerova, autobus 704 na lince 12.jpg"); the SORs with the black face, an orange
# V over the green chin and a rear green above, white in the middle and orange below (580 on "Liberec I-Staré Město - náhradní autobusová doprava na zastávce Průmyslová škola (listopad 2026).jpg", 733 on
# "Fügnerova station, Liberec, 2026-04-22.jpeg", 742 on "Trams in Liberec (8).jpg"); the Urbino 18 IV with a green roof (busportal.cz 16634, zdopravy.cz 61259, 2020)
_LB = dict(body=WHITE, roof=ROOFW, lower=WHITE)


ST.TOWNS.update({
    "lb_ns": dict(_LB, skirt=(0.25, GREEN), stripe=(0.25, 0.50, ORANGE), disp=(0xEC, 0xEE, 0xE4), front=dict(bumper=GREEN, chin=GREEN, smile=ORANGE, mask=BLACK, corner=BLACK, trim=ORANGE),
                  rear=dict(bumper=ORANGE, panel=WHITE, upper=GREEN)),
    "lb_uw": dict(_LB, skirt=(0.25, GREEN), stripe=(0.25, 0.50, ORANGE), cant=GREEN, disp=LEDG, front=dict(bumper=ORANGE, bumper_mid=WHITE, mask=WHITE), rear=dict(bumper=ORANGE, panel=WHITE, upper=WHITE)),
    "lb_cit": dict(_LB, skirt=(0.25, GREEN), stripe=(0.25, 0.50, ORANGE), cant=GREEN, disp=LEDG, front=dict(bumper=ORANGE, mask=WHITE), rear=dict(bumper=ORANGE, panel=WHITE, upper=WHITE)),
    "lb_sol4": dict(_LB, roof=GREEN_ROOF, skirt=(0.25, GREEN), stripe=(0.25, 0.50, ORANGE), disp=AMBER, front=dict(bumper=GREEN, bumper_mid=ORANGE, mask=WHITE, stripe=WHITE),
                    rear=dict(bumper=ORANGE, panel=WHITE, upper=WHITE)),
})


# ---------------------------------------------------------------------- the regional single buses, by words only
def plain(key, body, seam, word=None, **kw):
    """one colour all over, black glazing; word: an optional row of letter blocks in white under the windows"""
    def side(self, bus, x, k, right):
        band = bus.band_at(x)
        c = int((x - (sum(bus.axles[:2]) / 2 - len(word) * bus.pw() / 2)) // bus.pw()) if word else -1
        if word and k == (band[0] if band else bus.R_BAND0) - 2 and 0 <= c < len(word):
            return WHITE if word[len(word) - 1 - c if right else c] == "#" else None
        return None
    cls = type("L_" + key.replace("-", "_"), (M.Livery,), dict(dict(slug=key, body=body, roof=body, ac=body, bumper=body, seam=seam, sticker=False, side=side), **kw))
    M.LIVERIES[key] = cls
    return cls


plain("lk-zluta", (0xF4, 0xC6, 0x12), (0xD2, 0xA6, 0x0A))
plain("lk-cervena", (0xC8, 0x20, 0x28), (0xA6, 0x18, 0x20))
plain("lk-litour", (0xC8, 0x1A, 0x24), (0xA2, 0x14, 0x1C), word="##.##.###.##.#")
plain("lk-seda", (0x86, 0x8C, 0x92), (0x6E, 0x74, 0x7A))


class TourismoRHD17(JC.TourismoRHD16):
    """Mercedes-Benz Tourismo 17 RHD: the 14.0 m body of the 16 RHD/2 with a tag axle and one more window"""
    real_len = 14.0
    axles = (2.76, 9.35, 10.70)
    BAND = ((0.0, 14.0, 7, 13),)
    DOORS = ((0.32, 1.22, "hf"), (7.70, 8.55, "hf"))
    AC = (5.0, 8.4)
    HATCHES = (3.0, 11.8)

    def pillars(self, right):
        return (2.45, 4.35, 6.25, 9.95, 11.60, 12.80) if right else (2.45, 4.35, 6.25, 8.15, 10.05, 11.75, 12.80)

    def seams(self, right):
        return (4.2, 5.9, 12.1) if right else (4.2, 5.9, 7.6, 12.1)

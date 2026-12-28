"""Stop signs (označníky) set pixel by pixel, the owner's ruling of 28 December 2026 after their own CZR-Stops-ODIS: 26-31 px high, plates 6-8 px wide, flat colours, hard edges.

A model puts a Mark among its solids: `signs.post(tile, "khk")` for a stop, `signs.stand(tile, "pid")` for a stand under a canopy (a short sign, so it never meets the roof), `signs.tram(tile,
"pid_tram", c)` on a tram platform. gen_stops.py renders the stop without it and then sets the drawing on the finished picture, behind whatever stands nearer to the viewer (core.render's `probe`).

A drawing is one sign seen square on, a letter a pixel. It is slanted by one row every two columns, so the plate stands across the road; a round disc is left as it is, or it no longer looks round.
The sign stands at the head of the stop, beside the front of the standing bus. Its flag shows the picture from both sides, the timetable case shows its plain back where the bus comes from behind it,
and a flag fixed to one side of the post points away from the road.
"""
from __future__ import annotations

import numpy as np

import core

INK = dict(B=(0x1C, 0x58, 0xC4), b=(0x1E, 0x7E, 0xC8), N=(0x24, 0x2C, 0x86), W=(0xF4, 0xF5, 0xF5), K=(0x1E, 0x20, 0x26), P=(0xB4, 0xBA, 0xBE), p=(0x8C, 0x92, 0x98), S=(0x9A, 0xA0, 0xA6),
           L=(0xC8, 0xCE, 0xD4), D=(0x3A, 0x40, 0x48), R=(0xD8, 0x28, 0x2E), r=(0xA8, 0x1E, 0x26), Y=(0xF4, 0xC8, 0x24), y=(0xC8, 0x9A, 0x2A), g=(0x2E, 0x86, 0x5A), O=(0x30, 0xA0, 0x46),
           l=(0xC2, 0xD4, 0xE8), G=(0x5C, 0x62, 0x68), F=(0xE2, 0xE5, 0xE6), C=(0x1E, 0x34, 0xB4), o=(0xE4, 0x80, 0x22), E=(0x2F, 0x86, 0x4E), e=(0x22, 0x66, 0x3C), A=(0xE4, 0x4C, 0x24))
DISC = ["..BBBB..",
        ".BBBBBB.",
        "BBWWWWBB",
        "BWKKKKWB",
        "BWKKKKWB",
        "BBWWWWBB",
        ".BBBBBB.",
        "..BBBB.."]
BUS = ["BBBBBBBB",
       "BWWWWWWB",
       "BWWWWWWB",
       "BWKKKKWB",
       "BWKKKKWB",
       "BWWWWWWB",
       "BWWWWWWB",
       "BBBBBBBB"]
TRAM = ["BBBBBBBB",
        "BWWWWWWB",
        "BWWKKWWB",
        "BWWKKWWB",
        "BWWKKWWB",
        "BWWWWWWB",
        "BWWWWWWB",
        "BBBBBBBB"]
DIGIT = {"1": (".#.", "##.", ".#.", ".#.", ".#."), "2": ("##.", "..#", ".#.", "#..", "###"), "4": ("#.#", "#.#", "###", "..#", "..#")}


def n_(row, n):
    return [row] * n


class Drawing:
    """up: what both sides show; low / back: the part under it from the front and from behind; post: the column that stands at the sign's place; disc: how many rows at the top stay upright;
    short: the rows of the sign under a canopy (default: up on its post, 20 rows); along: the part under `up` stands along the road, turned 90 degrees, and runs from the post back along the stop"""

    def __init__(self, up, low, back=None, post=3, disc=0, flag=False, foot="...Pp...", short=None, along=False):
        self.up, self.low, self.back, self.post, self.disc, self.flag, self.along = up, low, back or low, post, disc, flag, along
        self.short = short or (up + n_(foot, max(3, 20 - len(up))))
        assert len({len(x) for x in self.up + self.low + self.back + self.short}) == 1 and len(self.low) == len(self.back), up


def framed(edge, inner, n):
    return n_(edge + inner + edge, n)


def pid(vehicle):
    """Prague: the narrow red frame with the blue square, the white panel of lines, timetables, the red box and open feet (photos Autobusová zastávka Lihovar, zastávkový sloupek; Bělohorská,
    autobusová zastávka Obora Hvězda, zastávkový sloupek; Praha, Zenklova, označník tramvajové zastávky Vychovatelna (1))"""
    v = ["RBWWWWBR", "RBKKKKBR", "RBKKKKBR", "RBWWWWBR"] if vehicle == "bus" else ["RBWKKWBR", "RBWKKWBR", "RBWKKWBR", "RBWWWWBR"]
    up = ["RRRRRRRR", "RBBBBBBR", *v, "RBBBBBBR", "RRRRRRRR", "RWWWWWWR", "RWBBWBWR", "RWWWWWWR", "RWBWBBWR", "RRRRRRRR"]
    low = ["RWWWWWWR", "RYYWLLWR", "RYYWWWWR", "RWWWLLWR", "RWWWWWWR", "RRRRRRRR", "RRRRRRRR"] + n_("R......R", 5) + ["RRRRRRRR"]
    back = n_("RSSSSSSR", 5) + n_("RRRRRRRR", 2) + n_("R......R", 5) + ["RRRRRRRR"]
    return Drawing(up, low, back, short=up + n_("R......R", 7) + ["RRRRRRRR"])


def brno(vehicle, led=False, mast=False):
    """Brno today, for buses, trolleybuses and trams (photo Brno, zastávka Faměrovo náměstí; the owner's choice of 28 December 2026 over the ochre post of 2010): one upright plate, the blue square,
    the blue band with the name and the red one below it (request stop), the lines, a light grey tube, a deep blue timetable case; led: the black board with red digits on top, at about half of the
    tram stops; mast: plate and case strapped to a lamp mast, whose arm reaches over the road"""
    v = n_("BWKKKKWB", 2) if vehicle == "bus" else ["BWKKKKWB", "BWKWWKWB", "BWKKKKWB"]        # the bus from the side, the tram from the front
    up = ["DDDDDDDD", "DRRDRRRD", "DDDDDDDD", "...Pp..."] * led + ["BBBBBBBB", "BWWWWWWB", *v, "BWWWWWWB", "BBBBBBBB", "WWWWWWWW", "NNNNNNNN", "RRRRRRRR", "WWWWWWWW", "WKWLLLLW", "WWWWWWWW"]
    low = n_("...Pp...", 3) + ["CCCCCCC.", "CWWCWWC.", "CLWCLWC.", "CWWCWWC.", "CWLCWLC.", "CWWCWWC.", "CCCCCCC."] + n_("...Pp...", 6)
    if mast:
        up = ["WWPPp...", "PP.Pp..."] + n_("...Pp...", 13) + up
    return Drawing(up, low, n_("...Pp...", 3) + n_("CCCCCCC.", 7) + n_("...Pp...", 6), flag=mast)


def flag_post(plate, text="W"):
    """a high dark post with the blue square and the name plate at one side (photos třída Míru, zastávka Třída Míru (02); Chrudim, zastávka před nádražím)"""
    up = ["D" + "." * 7, "DBBBBBBB", "DBWWWWWB", "DBWKKKWB", "DBWKKKWB", "DBWWWWWB", "DBBBBBBB", "D" + plate * 7, "D" + plate + text * 2 + plate + text * 2 + plate, "D" + plate * 7]
    return Drawing(up, n_("D" + "." * 7, 18), post=0, flag=True, foot="D.......")


def pillar(number):
    """Pardubice, the black slab of the terminals: the stop square, a glass case and the very large white number of the stand (photo Pardubice, zastávka Vápenka, stanoviště 2 s lávkou)"""
    d = ["KK" + "".join("W" if c == "#" else "K" for c in r) + "KKK" for r in DIGIT[number]]
    up = ["KKKKKKKK", "KBBBBBBK", "KBWWWWBK", "KBWKKWBK", "KBWWWWBK", "KBBBBBBK", "KKKKKKKK", *d, "KKKKKKKK"]
    return Drawing(up, ["KWWWWWWK", "KWLLLWWK", "KWWWWWWK", "KWLLWWWK", "KKKKKKKK"] + n_("KKKKKKKK", 6) + ["KGGGGGGK", "KKKKKKKK", "KKKKKKKK"],
                   n_("KKKKKKKK", 14), short=up + n_("KKKKKKKK", 7))


SIGNS = {
    # Hradec region (photo Jaroměř, zastávka Juta 2): the disc, the plate with the navy name band, a grey board
    "khk": Drawing(DISC + ["RWWWWWWW", "NNNNNNNN", "NWWWWWNN", "WWWWWWWW"], n_("...Pp...", 2) + [".SSSSSS.", ".SWWWWS.", ".SLLLWS.", ".SWWWWS.", ".SLLLWS.", ".SWWWWS.", ".SKKKKS.", ".SKKKKS.", ".SSSSSS."]
                   + n_("...Pp...", 5), n_("...Pp...", 2) + n_(".SSSSSS.", 9) + n_("...Pp...", 5), disc=8),
    # Pardubice region (photo Česká Třebová, Parník, Armaturka 1): the plate all white, a small board
    "pak": Drawing(DISC + ["WWWWWRNW", "WKKKKKKW", "WWWWWWWW"], n_("...Pp...", 4) + ["..LLLLL.", "..LWWWL.", "..LSSWL.", "..LWWWL.", "..LSSWL.", "..LWWWL.", "..LLLLL."] + n_("...Pp...", 7),
                   n_("...Pp...", 4) + n_("..LLLLL.", 7) + n_("...Pp...", 7), disc=8),
    # Vysočina, VDV: the disc with the green arrow up over the blue one down, the white plate with a green and a blue band, a grey board (photos Včelnička 20260701 155248; Netín - centrum,
    # zastávka, 2026-05, obr01)
    "vdv": Drawing(["..BBBB..", ".BBBBBB.", "BBWWOWBB", "BWOOOOWB", "BWBBBBWB", "BBWBWWBB", ".BBBBBB.", "..BBBB..", "WWWWWWWW", "OOOOOOOO", "BBBBBBBB"],
                   n_("...Pp...", 3) + [".SSSSSS.", ".SWWWWS.", ".SLLLWS.", ".SWWWWS.", ".SLLWWS.", ".SWWWWS.", ".SSSSSS."] + n_("...Pp...", 7), n_("...Pp...", 3) + n_(".SSSSSS.", 7) + n_("...Pp...", 7), disc=8),
    # Jihočeský kraj since the summer of 2026: the disc with a blue cap and foot and nothing in its white middle, on one tube with a light grey case (photos Valtínov, autobusová zastávka; Bus Vyšší Brod, klášter)
    "jhc": Drawing(["..BBBB..", ".BBBBBB.", "BBWWWWBB", "BWWWWWWB", "BWWWWWWB", "BBWWWWBB", ".BBBBBB.", "..BBBB.."], n_("...Pp...", 6) + [".LLLLLL.", ".LWWWWL.", ".LGGWGL.", ".LWWWWL.", ".LGWGGL.", ".LWWWWL.", ".LLLLLL."] + n_("...Pp...", 7),
                   n_("...Pp...", 6) + n_(".LLLLLL.", 7) + n_("...Pp...", 7), disc=8),
    # Liberec, the stands of the bus station: a green frame with a rounded top, a green disc with the white number, a black strip, the timetable below (photo Liberec Bus Station 1)
    "liberec_an": Drawing([".eEEEEe.", "eEEEEEEe", "EEWEWWEE", "EEWEEWEE", "EEWEWEEE", "EEWEWWEE", "eEEEEEEe", ".eEEEEe.", "eKKKKKKe", "eKFFFKKe", "eKKKKKKe"], ["eWWWWWWe", "eWLLWLWe", "eWWWWWWe", "eWLWLLWe", "eWWWWWWe", "eEEEEEEe"] + n_("e......e", 7), n_("eEEEEEEe", 6) + n_("e......e", 7), foot="e......e"),
    # České Budějovice, the city's posts: two light grey uprights with the square blue sign, the name plate and a timetable (photo ČBu, bus stop Větrná 01); the steel slab of the bigger stops with the black strip of red letters and the
    # blue bin (photo České Budějovice - nová zastávka E.Rošického)
    "dpmcb": Drawing(["BBBBBBBB", "BWWWWWWB", "BWKKKKWB", "BWKKKKWB", "BWWWWWWB", "BBBBBBBB", "PFFFFFFP", "PFNNNOFP", "PFFFFFFP"], ["PSSSSSSP", "PSWWWWSP", "PSLLWLSP", "PSWWWWSP", "PSLWLLSP", "PSWWWWSP", "PSSSSSSP"] + n_("P......P", 8), n_("PSSSSSSP", 7) + n_("P......P", 8), foot="P......P"),
    "dpmcb_led": Drawing(["KKKKKKKK", "KBBBBBBK", "KBWWWWBK", "KBKKKKBK", "KBWWWWBK", "KBBBBBBK", "KFKFKFFK", "KFFFFFFK", "KKKKKKKK", "KRRKRRRK", "KRKRRKRK", "KKKKKKKK"], ["SLLLLLLS", "SLWWWWLS", "SLGGWGLS", "SLWWWWLS", "SLLLLLLS", "SLWWWWLS", "SLGWGGLS", "SLWWWWLS", "SLLLLLLS"] + n_("SNNNNNNS", 5) + n_("SLLLLLLS", 2),
                         n_("SLLLLLLS", 16), foot="SLLLLLLS"),
    # Tábor, the stands of the bus station: an orange square with a black number over a white board (photos and street view of 2022)
    "tabor": Drawing(["oooooooo", "oKoKKKoo", "oKoKoKoo", "oKoKoKoo", "oKoKoKoo", "oKoKKKoo", "oooooooo", "WWWWWWWW", "WLLWLLWW", "WWWWWWWW", "WLWLLLWW", "WWWWWWWW"], n_("...Pp...", 3) + [".SSSSSS.", ".SWWWWS.", ".SLLWLS.", ".SWWWWS.", ".SSSSSS."] + n_("...Pp...", 6), n_("...Pp...", 3) + n_(".SSSSSS.", 5) + n_("...Pp...", 6)),
    # Karlovarský kraj: the disc with a blue cap and foot, in its white middle the V of a red and a blue wedge and two dark lines with a red one between them, no name plate; the light grey board with a dark blue band for the stop's name
    # (photos Jáchymov, označení zastávky IDOK; Lesík (Nejdek), autobusová zastávka 2020)
    "idok": Drawing(["..BBBB..", ".BBBBBB.", "BRWCWWWB", "BRCWKKKB", "BWRWRRRB", "BWWWKKKB", ".BBBBBB.", "..BBBB.."], n_("...Pp...", 6) + ["NNNNNNN.", "LWWLWWL.", "LWWLWWL.", "LLLLLLL.", "LWWLLLL.", "LLLLLLL."] + n_("...Pp...", 8),
                    n_("...Pp...", 6) + n_("LLLLLLL.", 6) + n_("...Pp...", 8), disc=8),
    # Karlovy Vary, DPKV: the older post on two legs, the blue bus square on the longer one, the white board with green and blue triangles and DPKV, the white timetable case in a bright red frame (street view of Tašovice and Závodiště, May 2023);
    # the new one, a thick light grey pole with everything on one side: the square, the white plate, the black display with orange rows, the case (photo Bus stop Slavie (Lidická, Karlovy Vary) 1, March 2026)
    "dpkv": Drawing(["..BBBBBB", "..BWWWWB", "..BKKKKB", "..BWWWWB", "..BBBBBB", "WOWWWWWW", "WbOWBBBW", "WOWWWWWW", "WKKWKKWW", "WWWWWWWW"], ["RRRRRRRR", "RWWWWWWR", "RLLWLLWR", "RWWWWWWR", "RLWLLLWR", "RWWWWWWR", "RRRRRRRR"] + n_("P.....P.", 7),
                    n_("RRRRRRRR", 1) + n_("RSSSSSSR", 5) + ["RRRRRRRR"] + n_("P.....P.", 7), foot="P.....P."),
    "dpkv_led": Drawing(["PSSSSSS.", "PBBBBBB.", "PBWWWWB.", "PBKKKKB.", "PBWWWWB.", "PBBBBBB.", "PWWWWWW.", "PWNNNOW.", "P.......", "PLLLLLLL", "PKKKKKKK", "PKooKooK", "PKKKKKKK", "PKooKoKK", "PLLLLLLL"], ["P.......", "PLLLLLL.", "PLWWWWL.", "PLSSWSL.", "PLWWWWL.", "PLSWSSL.", "PLWWWWL.", "PLLLLLL."] + n_("P.......", 5),
                        ["P......."] + n_("PLLLLLL.", 7) + n_("P.......", 5), post=0, flag=True, foot="P.......", short=["PBBBBBB.", "PBWWWWB.", "PBKKKKB.", "PBWWWWB.", "PBBBBBB.", "PWWWWWW.", "PWNNNOW."] + n_("P.......", 13)),
    # Ústecký kraj, villages: the plain old disc with the black bus, a light grey case with a blue head strip (photos Rybniště 04-2023 (10); Zastávka Hřensko, střed, tři označníky)
    "duk": Drawing(DISC, n_("...Pp...", 5) + ["bbbbbbb.", "LWWWWWL.", "LGGWGWL.", "LWWWWWL.", "LGWGGWL.", "LWWWWWL.", "LLLLLLL."] + n_("...Pp...", 7), n_("...Pp...", 5) + n_("LLLLLLL.", 7) + n_("...Pp...", 7), disc=8),
    # Ústí nad Labem: the bright red pillar with the lamp box on top, the blue square, the name on red, white fields down to the ground (transphoto.org 2167682, Mírové náměstí, August 2025, looked at only)
    "usti": Drawing(["RRRRRRRR", "RRRRRRRR", "rWWWWWWr", "RWBBBBWR", "RWBWWBWR", "RWBKKBWR", "RWBBBBWR", "RRRRRRRR", "RWWRWWWR", "RRRRRRRR"], ["RWWWWWWR", "RLLWLLWR", "RWWWWWWR", "RLWLLLWR", "RWWWWWWR", "RRRRRRRR", "RWWWWWWR", "RYYWbbWR", "RYYWbbWR", "RWWWWWWR", "RRRRRRRR", "RWWWWWWR", "RLLLWLWR", "RWWWWWWR", "RRRRRRRR"],
                    n_("rRRRRRRr", 15), foot="RRRRRRRR"),
    # Teplice: a dark blue frame on two tubes under a rounded hood, in front the blue square and white sheets, the back strong yellow panels (street pictures U Vlastního krbu and Divadlo, 2024 and 2026)
    "teplice": Drawing([".NNNNNN.", "NNNNNNNN"], ["NBBBBBBN", "NBWWWWBN", "NBKKKKBN", "NBWWWWBN", "NBKKKKBN", "NBBBBBBN", "NWWWWWWN", "NLLWLLWN", "NWWWWWWN", "NLWLLLWN", "NWWWWWWN", "NNNNNNNN"] + n_("N......N", 11),
                       n_("NYYYYYYN", 5) + ["NNNNNNNN"] + n_("NYYYYYYN", 5) + ["NNNNNNNN"] + n_("N......N", 11), foot="N......N"),
    # Most and Litvínov: the white plate with the blue square, the name on a pale yellow strip, the lines, a dark grey case; at the busy stops the black display with red figures on top (street pictures 51ca859d, cac9a557; transphoto.org 1874722)
    **{f"most{e}": Drawing(up + ["WWWWWWWW", "WBBBBBBW", "WBWWWWBW", "WBKKKKBW", "WBKWWKBW", "WBWWWWBW", "WBBBBBBW", "YYYYYYYY", "YKKYKKKY", "YYYYYYYY", "WKWKKWKW"], n_("...Pp...", 2) + ["DDDDDDDD", "DWWWWWWD", "DLLWLLWD", "DWWWWWWD", "DLWLLLWD", "DWWWWWWD", "DDDDDDDD"] + n_("...Pp...", 6),
                           n_("...Pp...", 2) + n_("DDDDDDDD", 7) + n_("...Pp...", 6)) for e, up in (("", []), ("_led", ["DDDDDDDD", "KRRKRRRK", "KKKKKKKK", "...Pp..."]))},
    # Chomutov and Jirkov: the blue square with a bus over a trolleybus, a white plate with a black rim, name and light blue line numbers, one grey tube (street picture Kadaňská kaplička, July 2024)
    "chomutov": Drawing(["BBBBBBBB", "BWWWWWWB", "BWKKKKWB", "BWWWWWWB", "BWKKKKWB", "BWWWWWWB", "BBBBBBBB", "WWWWWWWW", "WKKKKKKW", "WbWbWWWW", "WWWWWWWW"], n_("...Pp...", 4) + [".LLLLLL.", ".LWWWWL.", ".LGGWGL.", ".LWWWWL.", ".LGWGGL.", ".LLLLLL."] + n_("...Pp...", 7),
                        n_("...Pp...", 4) + n_(".LLLLLL.", 6) + n_("...Pp...", 7)),
    # Děčín: a flat pillar in an orange-red frame, a white head with a small black bus, the timetable behind glass, a red foot (street view of Tyršova and Masarykovo náměstí, April 2023, looked at only)
    "decin": Drawing(["AAAAAAAA", "AWWWWWWA", "AWKKKKWA", "AWKWWKWA", "AWWWWWWA", "AAAAAAAA"], ["AWWWWWWA", "ALLWLLWA", "AWWWWWWA", "ALWLLLWA", "AWWWWWWA", "ALLWLWWA", "AWWWWWWA", "AAAAAAAA"] + n_("ArrrrrrA", 6) + ["AAAAAAAA"], ["ASSSSSSA"] * 7 + ["AAAAAAAA"] + n_("ArrrrrrA", 6) + ["AAAAAAAA"], foot="AAAAAAAA"),
    # Liberecký kraj since 2019: the upright light plate with the blue square, the bus, under it the small blue disc of the stand, the name in blue and the line numbers in boxes, some of them red; a grey steel board with timetables
    # (photos Nedamov, zastávka 2 u koupaliště, zastávkový sloupek; Vrchovany, zastávka 2, označení, 2024)
    "idol": Drawing(["BBBBBBBB", "BWWWWWWB", "BWKKKKWB", "BWKKKKWB", "BWWWWWWB", "BWWBBWWB", "BBBBBBBB", "FFFFFFFF", "FBBBFBBF", "FKKFRRFF", "FFFFFFFF"],
                    n_("...Pp...", 2) + ["SSSSSSSS", "SWWSSWWS", "SWWSSWWS", "SSSSSSSS", "SWWSWWSS", "SWWSWWSS", "SSSSSSSS"] + n_("...Pp...", 8), n_("...Pp...", 2) + n_("SSSSSSSS", 7) + n_("...Pp...", 8)),
    # Liberec, DPMLJ: the red post with the white box on one side, a red frame with the timetable and a red box at its foot (photo Liberec I-Staré Město - čp. 59 v ulici 5. května, 2026); the grey frame of the bigger stops with the
    # blue square, the black name strip and the bin (photo Trams in Liberec (2), 2026); the same in light grey with the display on top (photo Liberec tram 2025 5)
    # the red post again: its plate stands across the road and points away from it, the timetable frame under it is turned along the road, from the pole back along the stop (photo Liberec I-Staré Město - náhradní autobusová doprava na zastávce
    # Průmyslová škola (listopad 2026); the owner on 28 December 2026: "the top part has different orientation")
    "dpmlj_red": Drawing(["RBBBBBB.", "RBWWWWB.", "RBWKKWB.", "RBKKKKB.", "RBWWWWB.", "RBBBBBB.", "RFFFFFF.", "RFNNNNF.", "RFKKRKF.", "RFFFFFF."],
                         n_("R.......", 4) + ["RRRRRRR.", "RWWWWWR.", "RLLWLLR.", "RWWWWWR.", "RLLLWLR.", "RWWWWWR.", "RRRRRRR."] + n_("R.....R.", 3) + n_("RRRRRRR.", 6), post=0, flag=True, foot="R.......", along=True),
    **{f"dpmlj_{k}": Drawing(top + [e + r.replace("1", c) + e for r in ["1BBBBBB1", "1BWWWWB1", "1BKKKKB1", "1BKKKKB1", "1BWWWWB1", "1BBBBBB1", "1KKKKKK1", "1KWWKWK1", "1KKKKKK1"]],
                             [e + r.replace("1", c) + e for r in ["1WWWWWW1", "1LLWLLW1", "1WWWWWW1", "1LLLWLW1", "1WWWWWW1"] + n_("1SSSSSS1", 4) + ["111GG111"] + n_("1.GGGG.1", 3) + n_("1......1", 2)],
                             [e + r.replace("1", c) + e for r in n_("1SSSSSS1", 9) + ["111GG111"] + n_("1.GGGG.1", 3) + n_("1......1", 2)], post=3 + len(e), foot=e + f"{c}......{c}" + e)
       for k, c, e, top in (("grey", "D", "", ["DDDDDDDD"]), ("led", "P", ".", ["PPPPPPPPPP", "PKRRKRRRKP", "PKKKKKKKKP", "PPPPPPPPPP"]))},          # the display is wider than its post, a T
    # Česká Lípa: two tubes joined at the top by a half circle, filled with white panels: the name, the blue square with a black bus, the lines in red; a white timetable board between the legs (photo Svatého Kříže CL MHD, 2023)
    "ceskalipa": Drawing(["..PPPP..", ".PWWWWP.", "PWKKKKWP", "PBBBBBBP", "PBWWWWBP", "PBKKKKBP", "PBWWWWBP", "PBBBBBBP", "PRRWRRWP", "PWWWWWWP", "PWRRWRRP"], ["PWWWWWWP", "PLLWLLWP", "PWWWWWWP", "PLWLLLWP", "PWWWWWWP", "PPPPPPPP"] + n_("P......p", 9),
                         ["PSSSSSSP"] * 5 + ["PPPPPPPP"] + n_("P......p", 9), foot="P......p"),
    # Plzeň region: the disc with the white band and the yellow and green mark (photo Rokycany, Dvořákova), on two legs or one tube
    "idpk": Drawing(["..BBBB..", ".BBBBBB.", "BBBBBBBB", "WWWWWWWW", "WYONNNNW", "WWWWWWWW", "BBBBBBBB", ".BBBBBB.", "PllllllP", "PlKKKKlP", "PllllllP"],
                    ["GGGGGGGG", "GWWGWWWG", "GLLGLLLG", "GWWGWWWG", "GLLGLLLG", "GWWGWWWG", "GGGGGGGG"] + n_("P......p", 11), ["GGGGGGGG"] + n_("GSSSSSSG", 5) + ["GGGGGGGG"] + n_("P......p", 11), disc=8,
                    foot="P......p"),
    "idpk1": Drawing(["..BBBB..", ".BBBBBB.", "BBBBBBBB", "WWWWWWWW", "WYONNNNW", "WWWWWWWW", "BBBBBBBB", ".BBBBBB.", "llllllll", "lKKKKKll", "llllllll"],
                     n_("...Pp...", 2) + [".GGGGGG.", ".GWWWWG.", ".GLLLWG.", ".GWWWWG.", ".GLLLWG.", ".GWWWWG.", ".GGGGGG."] + n_("...Pp...", 8), n_("...Pp...", 2) + n_(".GGGGGG.", 7) + n_("...Pp...", 8), disc=8),
    # Plzeň city (photo Doubravka)
    "pmdp": Drawing(BUS + ["..P..p..", "WWWWWWWW", "WKWKWKKW", "WWWWWWWW", "..P..p.."], ["LLLLLLLL", "gggggggg", "gWWWWYYg", "gLLWWYYg", "gWWWWWWg", "gLLWLLWg", "gWWWWWWg", "gggggggg"] + n_("..P..p..", 8),
                    ["LLLLLLLL"] + n_("gggggggg", 7) + n_("..P..p..", 8), foot="..P..p.."),
    # Zlín and Otrokovice (photo Poliklinika)
    "dszo": Drawing(["BBBBBBBB", "BWWWWWWB", "BWKKKKWB", "BWWWWWWB", "BWKKKKWB", "BWWWWWWB", "BBBBBBBB", "WWWWWWWW", "WNWNWNNW", "WWWWWWWW", "WNWNWWWW", "WWWWWWWW", ".B....B."],
                    ["BBBBBBBB", "BWWWWWWB", "BLLWLLWB", "BWWWWWWB", "BLLWLLWB", "BWWWWWWB", "BLLWLLWB", "BWWWWWWB", "BBBBBBBB"] + n_(".B....B.", 3) + n_(".BBB..B.", 5),
                    n_("BBBBBBBB", 9) + n_(".B....B.", 3) + n_(".BBB..B.", 5), foot=".B....B."),
    # Zlín region: the blue square with the Z
    "idzk": Drawing(["BBBBBBBB", "BWWWWWWB", "BWBBBBWB", "BWWWBWWB", "BWWBWWWB", "BWBBBBWB", "BWWWWWWB", "BBBBBBBB"], n_("...Pp...", 5) + [".NNNNNN.", ".NWWWWN.", ".NLLLWN.", ".NWWWWN.", ".NLLLWN.", ".NWWWWN.", ".NNNNNN."]
                    + n_("...Pp...", 8), n_("...Pp...", 5) + n_(".NNNNNN.", 7) + n_("...Pp...", 8)),
    # Ostrava since 2021 (photos Ostrava tram 2026 03, 06, 13): the anthracite mast with the blue flag at one side, the timetable at its foot
    "dpo": Drawing(["...D......", "...Dbbbbbb", "...DbWWWWb", "...DbWKKWb", "...DbWKKWb", "...DbWWWWb", "...DbWKKWb", "...DbWWWWb", "...Dbbbbbb", "...DbWWWbb", "...Dbbbbbb"],
                   n_("...D......", 2) + ["DDDDDD....", "DbbWWD....", "DWWWWD....", "DLLYYD....", "DWWYYD....", "DLLWWD....", "DWWWWD....", "DLLWWD....", "DDDDDD...."] + n_("D..D......", 8),
                   n_("...D......", 2) + n_("DDDDDD....", 9) + n_("D..D......", 8), post=3, flag=True, foot="...D......"),
    # the ODIS towns, after the owner's own CZR-Stops-ODIS: the yellow post with the framed flag at one side, the timetable with its yellow back
    "odis": Drawing(["..YYYYYYY", "..YWWWWWY", "..YWbbbWY", "..YWbWbWY", "..YWbbbWY", "..YWbWbWY", "..YWWWWWY", "..YbbbbbY", "..YYYYYYY", "..Y......"],
                    n_("..Y......", 2) + ["FFFFF....", "FWWWF....", "FLLWF....", "FWWWF....", "FLLWF....", "FFFFF...."] + n_("..Y......", 9), n_("..Y......", 2) + n_("YYYYY....", 6) + n_("..Y......", 9),
                    post=2, flag=True, foot="..Y......"),
    # Opava: the tall yellow frame on two legs, below the timetable the orange plate with the silver bin (photo Opava východ, z Janské ulice); Havířov: the long green oval with the round sign and the cream name plate;
    # Karviná and Frýdek-Místek: the flat green frame with rounded corners on one leg, the square sign, the green name strip, the tall timetable; the villages round them: two green tubes joined by a half circle
    # (stations_regular.md, posts 1c, 12, 13 and N; street view, looked at only)
    "opava": Drawing(["YYYYYYYY", "YBBBBBBY", "YBWWWWBY", "YBKKKKBY", "YBWWWWBY", "YBBBBBBY", "YYYYYYYY", "YbWWbWbY", "YYYYYYYY"],
                     ["YWWWWWWY", "YLLWLLWY", "YWWWWWWY", "YLLLWLWY", "YYYYYYYY", "YooooooY", "YoSSSSoY", "YoPPPPoY", "YoPPPPoY", "YoSSSSoY", "YooooooY", "YYYYYYYY", "Y......Y", "Y......Y", "Y......Y"],
                     n_("YSSSSSSY", 4) + ["YYYYYYYY"] + n_("YooooooY", 6) + ["YYYYYYYY"] + n_("Y......Y", 3), foot="Y......Y"),
    "havirov": Drawing(["..EEEE..", ".EBBBBE.", "EBBWWBBE", "EBWKKWBE", "EBWKKWBE", "EBBWWBBE", "E.BBBB.E", "EWWWWWWE", "EWNNWNWE", "EWWWWWWE"],
                       ["EFFFFFFE", "EFLLFLFE", "EFFFFFFE", "EFLFLLFE", "EFFFFFFE", "E......E", ".E....E.", "..EEEE.."] + n_("...Ee...", 7), n_("ESSSSSSE", 5) + ["E......E", ".E....E.", "..EEEE.."] + n_("...Ee...", 7), foot="...Ee..."),
    "karvina": Drawing([".EEEEEE.", "EBBBBBBE", "EBWWWWBE", "EBKKKKBE", "EBKKKKBE", "EBWWWWBE", "EBBBBBBE", "EEEEEEEE", "EWWEWEWE", "EEEEEEEE"],
                       ["EWWWWWWE", "ELLWLLWE", "EWWWWWWE", "ELLLWLWE", "EWWWWWWE", "ELLWLLWE", "EWWWWWWE", "EEEEEEEE"] + n_("...Ee...", 8), n_("EeeeeeeE", 7) + ["EEEEEEEE"] + n_("...Ee...", 8), foot="...Ee..."),
    # Ostrava before: the yellow fork with the rounded frame (photo Ostrava, Nová Ves, vodárna, zastávky)
    "dpo_old": Drawing(["..YYYY..", ".YBBBBY.", "YBWWWWBY", "YBWKKWBY", "YBWKKWBY", "YBWWWWBY", "YBBBBBBY", "YWWWWWWY", "YBBBBBBY", "YWWWWWWY", ".Y....Y.", "..YYYY.."],
                       n_("...Yy...", 2) + [".YYYYYY.", ".YWWWWY.", ".YLLLWY.", ".YWWWWY.", ".YLLLWY.", ".YYYYYY."] + n_("...Yy...", 8), n_("...Yy...", 2) + n_(".YYYYYY.", 6) + n_("...Yy...", 8), foot="...Yy..."),
    "pid": pid("bus"), "pid_tram": pid("tram"), "brno": brno("bus"), "brno_mast": brno("bus", mast=True), "brno_tram": brno("tram"), "brno_tram_led": brno("tram", led=True),
    # the bus stations of the Jihomoravský kraj, each with its own posts (pictures of 2021-2023 looked up by the Pardubice timetable session, posts_bus_stations.md): Kyjov, the orange timetable case on
    # two legs under a white cube with the number; Znojmo, a grey post with the blue plate, the bus in a white oval, over the number and a white board; Hodonín, the same oval over the red strip with
    # the stand, which really hangs from the roof; Břeclav, the black board with the yellow number over grey timetable boards
    "kyjov": Drawing([".WWWWWW.", ".WWNNWW.", ".WWWNWW.", ".WWWNWW.", ".WWWNWW.", ".WWWWWW.", "...oo...", "oooooooo", "oWWWWWWo", "oLLLWLWo", "oWWWWWWo", "oLLWLLWo", "oWWWWWWo", "oooooooo"], n_("o......o", 12), foot="o......o"),
    "znojmo": Drawing(["BBBBBBBB", "BBWWWWBB", "BWKKKKWB", "BWKKKKWB", "BBWWWWBB", "BBBBBBBB", "WWWKKWWW", "WWWWKWWW", "WWWWKWWW", "WWWWWWWW"],
                      n_("...Pp...", 2) + ["FFFFFFFF", "FLLWLLWF", "FWWWWWWF", "FLLWLLWF", "FFFFFFFF"] + n_("...Pp...", 9), n_("...Pp...", 2) + n_("SSSSSSSS", 5) + n_("...Pp...", 9)),
    "hodonin": Drawing(["BBBBBBBB", "BBWWWWBB", "BWKKKKWB", "BWKKKKWB", "BBWWWWBB", "BBBBBBBB", "RRRRRRRR", "RWWRWWWR", "RRRRRRRR"], n_("...Pp...", 17)),
    "breclav": Drawing(["KKKKKKKK", "KKKYYKKK", "KKKKYKKK", "KKKKYKKK", "KKKKYKKK", "KKKKKKKK", ".P....P.", "FFFFFFFF", "FLLWLLWF", "FWWWWWWF", "FLLWLLWF", "FFFFFFFF"], n_(".P....P.", 12), foot=".P....P."),
    # Hradec Králové city (photo Zastávka Moravské Předměstí): two light uprights, the square with bus and trolleybus, the lines, the clock, long timetables
    "dpmhk": Drawing(["KKKKKKKK", "FFFFFFFF", "FBBBBBBF", "FBWWWWBF", "FBKKKKBF", "FBWWWWBF", "FBKKKKBF", "FBBBBBBF", "FWWWWWWF", "FWKKWKWF", "FWWWWWWF", "FGDDDDGF", "FFFFFFFF"],
                     ["FWWWWWWF", "FYYWLLWF", "FWWWWWWF", "FLLWYYWF", "FWWWWWWF", "FYYWLLWF", "FWWWWWWF", "FFFFFFFF", "FSSSSSSF", "FFFFFFFF"] + n_("F......F", 6), n_("FSSSSSSF", 10) + n_("F......F", 6), foot="F......F"),
    # Jihlava (photo Jiráskova ul. (zastávka trolejbusu) 01): two light uprights, the yellow name strip, the blue square, the red strip, timetables; Třebíč (photo Třebíč, Karlovo náměstí,
    # zastávkový sloupek): the display on top, blue plates
    "jihlava": Drawing(["FFFFFFFF", "FYYYYYYF", "FYKKKKYF", "FBBBBBBF", "FBWWWWBF", "FBKKKKBF", "FBKKKKBF", "FBWWWWBF", "FBBBBBBF", "FRRRRRRF"],
                       ["FWWWWWWF", "FLLWLLWF", "FWWWWWWF", "FLLWLLWF", "FWWWWWWF", "FLLWLLWF", "FWWWWWWF", "FFFFFFFF"] + n_("F......F", 9), n_("FSSSSSSF", 7) + ["FFFFFFFF"] + n_("F......F", 9), foot="F......F"),
    "trebic": Drawing(["GGGGGGGG", "FLLLLLLF", "FLKKLKLF", "FLLLLLLF", "FBBBBBBF", "FBWWWWBF", "FBKKKKBF", "FBWWWWBF", "FBBBBBBF", "FFFFFFFF", "FBWWWBBF", "FBBBBBBF", "FFFFFFFF"],
                      ["FBBBBBBF", "FYYWWWWF", "FWWLLWWF", "FBWWWWBF", "FBBBBBBF"] + n_("F......F", 9), n_("FSSSSSSF", 5) + n_("F......F", 9), foot="F......F"),
    # the old ČSAD posts: the yellow walking stick with the disc in its bend (photo Zastávka Řestoky 03), the two tubes with the disc in the arch (photo Jevíčko, zastávka škola)
    "hoop": Drawing(["..YYYY..", ".YWWWWY.", "YWWWWWWY", "YWKKKKWY", "YWKKKKWY", "YWWWWWWY", "Y.WWWW.Y", "Y......."], n_("Y.......", 3) + ["YWWWW...", "YWLLW...", "YWWWW...", "YWLLW...", "YWWWW...", "YWLLW...", "YWWWW..."]
                    + n_("Y.......", 9), n_("Y.......", 3) + n_("YSSSS...", 7) + n_("Y.......", 9), post=0, disc=8, foot="Y......."),
    "arch": Drawing(["..PPPP..", ".PBBBBP.", "PBBWWBBP", "PBKKKKBP", "PBBWWBBP", "P.BBBB.P", "P......P", "P......P"], ["SSSSSSSS", "SWWSWWSS", "SLWSLWSS", "SWWSWWSS", "SLWSLWSS", "SSSSSSSS"] + n_("P......P", 12),
                    n_("SSSSSSSS", 6) + n_("P......P", 12), disc=8, foot="P......P"),
    # Pardubice city: the square and the framed name plate on a tube with the green bin (photo Černá za Bory, Na Vsi); the panel post (photo U Kostelíčka)
    "dpmp": Drawing(BUS + ["KKKKKKKK", "KWWWWWWK", "KWKKWKWK", "KKKKKKKK"], n_("...Pp...", 2) + ["..FFFF..", "..FLLF..", "..FFFF..", "..FLLF..", "..FFFF.."] + n_("...Pp...", 2) + n_("..OOOO..", 4) + n_("...Pp...", 3),
                    n_("...Pp...", 2) + n_("..SSSS..", 5) + n_("...Pp...", 2) + n_("..OOOO..", 4) + n_("...Pp...", 3)),
    "dpmp_board": Drawing(["F......F", "FBBBBBBF", "FBWWWWBF", "FBKKKKBF", "FBKKKKBF", "FBWWWWBF", "FBBBBBBF", "FWWWWWWF", "FWKKKWWF", "FWWWWWWF", "FFRRRRFF"],
                          ["FFFFFFFF", "FWWWWWWF", "FLLWLLWF", "FWWWWWWF", "FLLWLLWF", "FWWWWWWF", "FLLWLLWF", "FFFFFFFF"] + n_("F......F", 9), n_("FSSSSSSF", 8) + n_("F......F", 9), foot="F......F"),
    "pillar1": pillar("1"), "pillar2": pillar("2"), "pillar4": pillar("4"),
    "flag_dark": flag_post("D"), "flag_blue": flag_post("B"),
    # a plain stand sign: the square over a timetable, the post in the colour of its station ("1")
    "plain": Drawing(BUS, n_("...11...", 4) + [".FFFFFF.", ".FLLLWF.", ".FWWWWF.", ".FLLWWF.", ".FFFFFF."] + n_("...11...", 9), foot="...11..."),
    # a stand with its number on a white box under the square
    "number": Drawing(["BBBBBBBB", "BWWWWWWB", "BWKKKKWB", "BWKKKKWB", "BWWWWWWB", "BBBBBBBB", "WWWWWWWW", "WWNNWWWW", "WWWNWWWW", "WWWNWWWW", "WWWNWWWW", "WWWWWWWW"], n_("...11...", 3) + [".FFFFFF.", ".FLLLFF.", ".FFFFFF.", ".FLLFFF.", ".FFFFFF."] + n_("...11...", 10), foot="...11..."),
    # Hradec Králové's terminals (photo Terminál hromadné dopravy 05): the square in the station's colour ("1") with the letter of the stand, the coloured strip ("2"), lines, a timetable
    "hk": Drawing(["P.......", "P1111111", "P1WWW111", "P1W11W11", "P1WWW111", "P1W11W11", "P1WWW111", "P1111111", "P2222222", "P2222222", "PWWWWWWW", "PWKKWKKW", "PWWWWWWW"],
                  ["PWWWWWWW", "PLLLWLLW", "PWWWWWWW", "PLLWLLLW", "PWWWWWWW", "PWWWWWWW"] + n_("P.......", 8), n_("PSSSSSSS", 6) + n_("P.......", 8), foot="P......."),
    # Třebíč, the stands at the railway station: a dark tube, the blue square, under it the small blue plate with the number (photo Třebíč, žel. st., stanoviště 1 - 5); Havlíčkův Brod: the kraj's round sign and
    # the number on an orange tube (photo Terminál Havlíčkův Brod 05)
    "trebic_stand": Drawing(["BBBBBBBB", "BWWWWWWB", "BWKKKKWB", "BWKKKKWB", "BWWWWWWB", "BBBBBBBB", "...DD...", "..BBBBB.", "..BBWBB.", "..BBWBB.", "..BBBBB."], n_("...DD...", 18), foot="...DD..."),
    # Olomouc, the yellow tram pillar with the dark head; Beroun, the white pillar with the blue number
    "olomouc": Drawing(["DDDDDDDD", "DWWWWWWD", "DWKKKKWD", "DWKWWKWD", "DWKKKKWD", "DWWWWWWD", "DDDDDDDD", "YYYYYYYY"],
                       ["YWWWWWWY", "YLLLWLLY", "YWWWWWWY", "YLLWLLWY", "YWWWWWWY", "YLLLWLLY", "YWWWWWWY"] + n_("YYYYYYYY", 12), n_("YYYYYYYY", 19), foot="YYYYYYYY"),
    "beroun": Drawing(["WWWWWWWW", "WBBBBBBW", "WBWWWWBW", "WBKKKKBW", "WBWWWWBW", "WBBBBBBW", "WWWWWWWW", "WNNNNNNW", "WNNWWNNW", "WNNNWNNW", "WNNNWNNW", "WNNNWNNW", "WNNNNNNW", "WWWWWWWW"], ["WSSSSSSW", "WSLLLSSW", "WSSSSSSW", "WSLLSSSW", "WSSSSSSW"] + n_("WWWWWWWW", 12), n_("WWWWWWWW", 17), foot="WWWWWWWW"),
}

# Stráž pod Ralskem, a white plate with the big dark blue letter of the canopy on a bright blue post (photos Stráž pod Ralskem, autobusové nádraží (1) and (2))
for _l, _r in (("a", ["WWNNNNWW", "WNNWWNNW", "WNNWWNNW", "WNNNNNNW", "WNNWWNNW", "WNNWWNNW"]), ("b", ["WNNNNNWW", "WNNWWNNW", "WNNNNNWW", "WNNWWNNW", "WNNWWNNW", "WNNNNNWW"])):
    SIGNS[f"letter_{_l}"] = Drawing(["WWWWWWWW", *_r, "WWWWWWWW", "WLLLWLLW", "WWWWWWWW"], n_("...bb...", 12), foot="...bb...")
# Karlovarský kraj. Cheb: the blue square, under it the narrow dark green name plate, the lines and a small case on one tube (photo MHD CHEB 4). Mariánské Lázně: two deep blue legs, the trolleybus on the square, the name and the lines in white squares, tariff and timetable (photo Mariánské Lázně, zastávka
# Úšovická křižovatka). Karlovy Vary, terminál: a white plate with the big number on two grey posts (photo Karlovy Vary, terminál (03)). Sokolov: two tubes with a red display, the blue square with the number and a case (photo Sokolov u Terminálu). Cheb's stands: a tall dark blue plate
SIGNS["cheb"] = Drawing(["BBBBBBBB", "BWWWWWWB", "BWKKKKWB", "BWKKKKWB", "BWWWWWWB", "BBBBBBBB", "...PP...", ".eeeeee.", ".eWWeWe.", ".eeeeee."], ["WWWWWWWW", "WLLWLLWW", "WWWWWWWW", "WLWLLWLW", "WWWWWWWW"] + n_("...Pp...", 9), n_("SSSSSSSS", 5) + n_("...Pp...", 9))
SIGNS["mlazne"] = Drawing(["CCCCCCCC", "CWWKWWWC", "CWKKKKWC", "CWKKKKWC", "CWWWWWWC", "CCCCCCCC", "CWWCWWWC", "CCCCCCCC", "CWCWCWCC", "CCCCCCCC"], ["CWWWWWWC", "CLLLWLLC", "CWWWWWWC", "CLLWLLWC", "CWWWWWWC", "CCCCCCCC", "CLWLLWLC", "CLWLLWLC", "CCCCCCCC"] + n_("C......C", 6), n_("CSSSSSSC", 8) + ["CCCCCCCC"] + n_("C......C", 6), foot="C......C")
SIGNS["kv_number"] = Drawing(["WWWWWWWW", "OOWWWWbb", "WWWKKWWW", "WWWWKWWW", "WWWWKWWW", "WWWWKWWW", "WWWKKKWW", "WWWWWWWW"], [".PSSSSP.", ".PWWWWP.", ".PWLLWP.", ".PWWWWP.", ".PSSSSP."] + n_(".P....P.", 9), foot=".P....P.")
SIGNS["sokolov"] = Drawing(["SSSSSSSS", "DRRDRRRD", "DDDDDDDD", "DRRRDRRD", ".P....P.", "PBBBBBBP", "PBWWWWBP", "PBWBWWBP", "PBWBWWBP", "PBWWWWBP", "PBBBBBBP", "PWLLWLWP", ".PSSSSP.", ".PWWWWP.", ".PWLLWP.", ".PSSSSP."], n_(".P....P.", 9), foot=".P....P.")
SIGNS["cheb_stand"] = Drawing([".NNNNNN.", ".NWWNNN.", ".NWNWNN.", ".NWWNNN.", ".NWNWWN.", ".NWWNWN.", ".NNNNNN.", ".NNNNNN.", ".NLLLLN.", ".NNNNNN."], n_("...pp...", 12), foot="...pp...")
# Roudnice nad Labem, Karlovo náměstí: a slim white-grey pillar with a dark blue head field and the white number of the stand (Panoramax, July 2024). Děčín's bus station: a grey-white pillar, on its head the number twice and a small bus (photo Děčín, autobusové nádraží, stání 4)
SIGNS["roudnice"] = Drawing([".WWWWWW.", ".WNNNNW.", ".WNWNNW.", ".WNNWNW.", ".WNWNNW.", ".WNNWNW.", ".WNWNNW.", ".WNNNNW.", ".WWWWWW."], [".WLLLLW.", ".WWWWWW.", ".WLLWLW.", ".WWWWWW.", ".WLWLLW.", ".WWWWWW."] + n_(".WWWWWW.", 7), n_(".SSSSSS.", 13), foot=".WWWWWW.")
SIGNS["decin_stand"] = Drawing(["WWWWWWWW", "WNWKKWNW", "WNNKKKNN", "WWNKKKWN", "WWWWWWWW", "SSSSSSSS", "SCCCCCCS", "SCLCLLCS", "SCLLCLCS", "SCCCCCCS", "SWGWWGWS", "SGWWGWWS", "SWWGWWGS", "SSSSSSSS"], n_("SFFFFFFS", 8), n_("SSSSSSSS", 8), foot="SFFFFFFS")
_v = SIGNS["arch"]
SIGNS["arch_green"] = Drawing(*[[r.replace("P", "E").replace("p", "e") for r in q] for q in (_v.up, _v.low, _v.back)], disc=_v.disc, post=_v.post, short=[r.replace("P", "E").replace("p", "e") for r in _v.short])
_v = SIGNS["vdv"]
SIGNS["vdv_orange"] = Drawing(*[[r.replace("P", "o").replace("p", "o") for r in q] for q in (_v.up, _v.low, _v.back)], disc=_v.disc, foot="...oo...")


# ----------------------------------------------------------------- marks
_ACROSS = [False]


def across(sign, tile):
    """what `sign` draws, about to be mirrored to the other kerb: a bin beside it goes to that kerb's head"""
    _ACROSS[0] = True
    try:
        return sign(tile)
    finally:
        _ACROSS[0] = False


def ew(tile):
    return tile.orient == 1


def head(tile, near=None, off=0.07):
    """where the front of the vehicle stands: the west end on the far side of an east - west road, the south end on the far side of a north - south one, the other ends on the near side"""
    near = tile.near != _ACROSS[0] if near is None else near
    return off if ew(tile) != near else 1 - off


def span(tile, d0, d1):
    """the stretch of the tile from d0 to d1, counted from the end with the head"""
    return (d0, d1) if head(tile) < 0.5 else (1 - d1, 1 - d0)


class Mark(core.Solid):
    """a stop sign among a model's solids; it never meets a ray (gen_stops.py takes it out)"""

    def __init__(self, tile, name, c, z=0.0, short=False, off=0.07, near=None, part=None, **ink):
        super().__init__(lambda p: np.full(np.shape(p[0]), 1e6), snow=False)
        self.tile, self.name, self.c, self.z, self.short, self.off, self.colours = tile, name, c, z, short, off, ink
        self.near = tile.near if near is None else near
        self.part = part or ("front" if self.near else "back")
        self.nocut = True

    @property
    def outside(self):
        """under a canopy over the near kerb the sign stands behind the platform, before its back wall: at the kerb the roof would hide it"""
        return self.short and self.near

    def other_side(self, part="front"):
        """the same sign for the other kerb (core.mirrored)"""
        return Mark(self.tile, self.name, self.c, self.z, self.short, self.off, not self.near, part, **self.colours)

    def pixels(self):
        """(x, y, height over the ground there, colour) of every pixel of the finished 128 x 128 picture"""
        d, t = SIGNS[self.name], self.tile
        front = ew(t) != self.near                             # the viewer sees the front of the timetable
        rows = d.short if self.short else d.up + (d.low if front else d.back)
        turned = len(d.up) if d.along and not self.short else len(rows)            # from this row on the part along the road
        post = d.post
        if d.flag and not front:                               # the flag always points away from the road
            rows, post = [r[::-1] if j < turned else r for j, r in enumerate(rows)], len(rows[0]) - 1 - post
        c = self.c
        if self.outside:
            c = 0.012
        a, c = head(t, self.near, self.off), (1 - c if self.near else c)
        u, v = (a, c) if ew(t) else (c, a)
        z0 = float(core.true_z(self.z))
        X, Y = int(round(64 + (u - v) * 64)), int(round(64.5 + (u + v) * 32 - z0)) - 1
        ink, out = {**INK, **{k.lstrip("_"): v for k, v in self.colours.items()}}, []
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != ".":
                    h = len(rows) - 1 - j
                    if j >= turned:                                    # away from the head: to the right on the far kerb, to the left on the near one
                        k = i - d.post
                        out.append((X + (-k if self.near else k), Y - h + (k // 2) * (1 if ew(t) != self.near else -1), z0 + h, ink[ch]))
                        continue
                    s = 0 if j < d.disc else ((i - post) // 2) * (-1 if ew(t) else 1)
                    out.append((X + i - post, Y - h + s, z0 + h, ink[ch]))
        return out


def leads(tile):
    """whether the head of the stop is on this tile: no tile of a stop follows in the direction the vehicle stands"""
    return tile.end_a1 if head(tile) > 0.5 else tile.end_a0


def post(tile, name, c=0.10, **k):
    """a stop's sign in the verge or on the pavement; a stop of several tiles has one, on the tile with its head (the owner on Ostrava, Elektra, 28 December 2026: "you are doubling označníky")"""
    return [Mark(tile, name, c, **k)] if leads(tile) else []


def stand(tile, name, c=0.185, z=2.0, **k):
    """the short sign of a stand under a canopy, on its platform"""
    return [Mark(tile, name, c, z=z, short=True, off=k.pop("off", 0.09), **k)]


def tram(tile, name, c, z=0.0, **k):
    """on a tram platform: only on the tile with its head; short=True under a canopy"""
    at_a1 = ew(tile) == bool(tile.near)
    return [Mark(tile, name, c, z=z, off=k.pop("off", 0.11), **k)] if (tile.end_a1 if at_a1 else tile.end_a0) else []


def renamed(model, names):
    """the same station with other signs: {drawing now: drawing instead}"""
    def with_other(tile, **params):
        S = model(tile, **params)
        for m in S:
            if isinstance(m, Mark):
                m.name = names.get(m.name, m.name)
        return S
    with_other.__dict__.update(model.__dict__)
    with_other.__doc__ = model.__doc__
    return with_other


def signed(model, name, both=False, **k):
    """a bus station whose own model has no sign, with one at the head of every stand; both: a stand on each kerb"""
    def with_sign(tile, **params):
        S = stand(tile, name, **k)
        return model(tile, **params) + S + ([m.other_side() for m in S] if both else [])
    with_sign.__dict__.update(model.__dict__)
    with_sign.__doc__ = model.__doc__
    return with_sign


def field(marks):
    """(height, colour) of the marks on the picture, -1 where there is none"""
    n = core.TILE
    H, C = np.full((n, n), -1.0), np.zeros((n, n, 3))
    for m in marks:
        for x, y, h, col in m.pixels():
            h += core.ZMAX if m.outside else 0                  # nothing of this tile stands before it
            if 0 <= x < n and 0 <= y < n and h > H[y, x]:
                H[y, x], C[y, x] = h, col
    return H, C

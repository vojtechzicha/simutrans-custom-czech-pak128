"""Town fleets of the Ústecký kraj (Ústí nad Labem, Teplice, Chomutov - Jirkov) and of Vysočina (Jihlava, Třebíč,
Havlíčkův Brod, Žďár nad Sázavou) on the bodies of sor_town.py and solaris_town.py. The paints were read off photographs of
transphoto.org, busphoto.eu and Wikimedia Commons (28 December 2026; the numbers stand at each palette); the vehicles follow the
lists of the Ústecký and the Vysočina timetable session.

    python tools/busrender/more_towns.py [family ...] [--yaml] [--preview DIR]

A family names the existing one whose figures it copies (`like`), so a page that swaps its stand-in keeps capacity and speed."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import dpmhk as H                    # noqa: E402
import dpo_solaris as DS             # noqa: E402
import odis_town as OT               # noqa: E402
import solaris_town as SO            # noqa: E402
import sor_town as ST                # noqa: E402

WHITE, ROOFW, BLACK, SILVER, AMBER, LEDG = ST.WHITE, ST.ROOFW, ST.BLACK, ST.SILVER, ST.AMBER, ST.LEDG
GREY_POLES = dict(pole=(0xB4, 0xB8, 0xBC), tip=(0x30, 0x32, 0x34), base=(0.15, (0x50, 0x54, 0x58)))


def tail(colour, a, b):
    """the lower body in `colour` from a slant between a (at the skirt) and b (at the windows) to the rear end; metres"""
    def draw(v, p, u, right):
        za, zb = getattr(v, "ZB", None), getattr(v, "ZBAND0", None)
        if za is None:
            za, zb = v.Z0, v.ZWIN0
        r = min(1.0, max(0.0, (p.z - za) / (zb - za)))
        return colour if u >= v.M(a + (b - a) * r) else None
    return draw


# ---------------------------------------------------------------------- Teplice
# 30Tr 110 (transphoto 1962711), 32Tr 113 (2031509), 33Tr 221 (2031506), 28Tr 216 (2324413): yellow roof and roof boxes, the
# yellow band under the black glazing over the blue lower half; the SOR NS bodies edge the black front in blue with a yellow smile
# over the blue bumper. The rears follow the yellow rear corners of these photographs
TP_YEL, TP_ROOF, TP_BLUE = (0xF6, 0xCC, 0x1A), (0xFA, 0xD6, 0x30), (0x26, 0x44, 0xA6)
_TP = dict(body=TP_YEL, roof=TP_ROOF, lower=TP_YEL, skirt=(0.50, TP_BLUE), disp=AMBER, poles=GREY_POLES)
ST.TOWNS.update({
    "tp_ns": dict(_TP, front=dict(bumper=TP_BLUE, chin=TP_BLUE, smile=TP_YEL, mask=BLACK, corner=SILVER, trim=TP_BLUE),
                  rear=dict(bumper=TP_BLUE, panel=TP_YEL, upper=TP_YEL)),
    "tp_nb": dict(_TP, cant=TP_YEL, disp=LEDG, front=dict(bumper=TP_BLUE, chin=TP_YEL, mask=TP_YEL, band=TP_YEL, trim=TP_YEL),
                  rear=dict(bumper=TP_BLUE, panel=TP_YEL, upper=TP_YEL)),
    "tp_sol": dict(_TP, cant=TP_YEL, polecol="26tr", front=dict(bumper=TP_BLUE, mask=TP_YEL, stripe=TP_YEL),
                   rear=dict(bumper=TP_BLUE, panel=TP_YEL, upper=TP_YEL, stripe=TP_YEL)),
})

# ---------------------------------------------------------------------- Ústí nad Labem
# white over red: 27Tr 612 (transphoto 1961701) and 645 (2083484, Urbino IV: red wheel arches and rear end), 28Tr 412 (2083481),
# Urbanway 65 and 807 (busphoto 590661, 764956), Urbino 15 202 (666772), SOR NS 12 106 (879161) and NS 18 811 (990633): the
# black front edged in red over a white nose, the red climbing to the windows at the rear. The A/C unit over the cab of the
# Urbino III bodies is red. The Urbino 18 805 was seen under an advert only and gets the city paint
UL_RED = (0xE0, 0x2E, 0x26)
_UL = dict(body=WHITE, roof=ROOFW, lower=WHITE, skirt=(0.50, UL_RED), disp=AMBER)
_UL_REAR = dict(bumper=UL_RED, panel=WHITE, upper=WHITE)
_UL_NS = dict(bumper=WHITE, chin=WHITE, smile=WHITE, mask=BLACK, corner=BLACK, trim=UL_RED)
ST.TOWNS.update({
    "ul_ns12": dict(_UL, decal=tail(UL_RED, 6.70, 8.10), front=_UL_NS, rear=dict(bumper=UL_RED, panel=UL_RED, upper=BLACK)),
    "ul_ns18": dict(_UL, decal=tail(UL_RED, 15.60, 17.00), front=_UL_NS, rear=dict(bumper=UL_RED, panel=UL_RED, upper=BLACK)),
    "ul_uw": dict(_UL, front=dict(bumper=UL_RED, mask=WHITE), rear=_UL_REAR),
    "ul_sol": dict(_UL, ac_front=UL_RED, polecol="26tr", front=dict(bumper=UL_RED, mask=WHITE), rear=_UL_REAR),
    "ul_sol_cng": dict(_UL, front=dict(bumper=UL_RED, mask=WHITE), rear=_UL_REAR),
    "ul_sol4": dict(_UL, arch=(UL_RED, 0.20), polecol="26tr", decal=tail(UL_RED, 15.40, 16.40),
                    front=dict(bumper=UL_RED, bumper_mid=WHITE, mask=WHITE), rear=dict(bumper=UL_RED, panel=UL_RED, upper=WHITE)),
})

# ---------------------------------------------------------------------- Chomutov - Jirkov
# white, the light blue lower band under a grey stripe, blue bumper: 26Tr 109 (transphoto 2336159), 27Tr 030 (2169501), Urbino 18
# IV 324 (busphoto 665058). The Urbanway 263 was seen only under the company's own CNG graphic (879116) and gets the city paint; the
# SOR NSG of December 2026 were not on any photograph, their front is assumed
CH_BLUE, CH_GREY = (0x36, 0x92, 0xDC), (0xB2, 0xB6, 0xBA)
_CH = dict(body=WHITE, roof=ROOFW, lower=WHITE, skirt=(0.25, CH_BLUE), stripe=(0.25, 0.50, CH_GREY), disp=AMBER)
_CH_REAR = dict(bumper=CH_BLUE, panel=WHITE, upper=WHITE)
ST.TOWNS.update({
    "ch_sol": dict(_CH, polecol="26tr", front=dict(bumper=CH_BLUE, mask=WHITE), rear=_CH_REAR),
    "ch_uw": dict(_CH, front=dict(bumper=CH_BLUE, mask=WHITE), rear=_CH_REAR),
    "ch_ns": dict(_CH, front=dict(bumper=CH_BLUE, chin=CH_BLUE, smile=WHITE, mask=BLACK, corner=SILVER, trim=WHITE),
                  rear=dict(bumper=CH_BLUE, panel=WHITE, upper=BLACK)),
})

# ---------------------------------------------------------------------- Jihlava
# cream, the red band low on the side over a dark grey skirt, the thin red line over the windows: TNS 12 20 (transphoto 2260274),
# 32Tr 100 (2353643), 26Tr 94 (2095753, Urbino IV: the red climbs round the wheel arches), Commons "RadniceBusJihlava.jpg" (Urbino
# 237) and "CitelisJihlava.jpg"
JI_CREAM, JI_ROOF, JI_RED, JI_GREY = (0xEF, 0xE5, 0xCC), (0xF2, 0xEA, 0xD6), (0xD9, 0x32, 0x2A), (0x43, 0x4A, 0x52)
_JI = dict(body=JI_CREAM, roof=JI_ROOF, lower=JI_CREAM, skirt=(0.25, JI_GREY), stripe=(0.25, 0.50, JI_RED), disp=AMBER, poles=GREY_POLES)
ST.TOWNS.update({
    "ji_ns": dict(_JI, cant=JI_RED, front=dict(bumper=JI_RED, chin=JI_RED, smile=JI_CREAM, mask=BLACK, corner=SILVER, trim=JI_RED),
                  rear=dict(bumper=JI_RED, panel=JI_CREAM, upper=BLACK)),
    "ji_cit": dict(_JI, cant=JI_RED, front=dict(bumper=JI_RED, mask=JI_CREAM), rear=dict(bumper=JI_RED, panel=JI_CREAM, upper=JI_CREAM)),
    "ji_sol": dict(_JI, cant=JI_RED, polecol="26tr", front=dict(bumper=JI_RED, mask=JI_CREAM, stripe=JI_CREAM),
                   rear=dict(bumper=JI_RED, panel=JI_CREAM, upper=JI_CREAM, stripe=JI_CREAM)),
    "ji_sol4": dict(_JI, arch=(JI_RED, 0.20), polecol="26tr", front=dict(bumper=BLACK, bumper_mid=JI_RED, mask=JI_CREAM, stripe=JI_CREAM),
                    rear=dict(bumper=JI_RED, panel=JI_CREAM, upper=JI_CREAM, stripe=JI_CREAM)),
    # Urbanway 10,5M No 240: plain cream (busphoto 661519)
    "ji_uw": dict(body=JI_CREAM, roof=JI_ROOF, lower=JI_CREAM, cant=JI_CREAM, disp=AMBER, front=dict(bumper=JI_CREAM, mask=JI_CREAM),
                  rear=dict(bumper=JI_CREAM, panel=JI_CREAM, upper=JI_CREAM)),
})

# ---------------------------------------------------------------------- Třebíč, Havlíčkův Brod, Žďár
# Třebíč, SOR NS 12 of 2024 (busphoto 851715, 851713): the broad red band
# under the windows, down to the ground ahead of the front wheel, white under it over a black sill, the black front edged in red
TR_RED = (0xD8, 0x26, 0x2B)


def trebic(v, p, u, right):
    return TR_RED if u < v.axles[0] + 0.45 or p.z >= v.ZB + 0.50 else None


# Havlíčkův Brod, TS (busphoto 673263, 653517): white, the lower third red, the "TS HB"
# mark behind the front wheel
HB_RED = (0xD4, 0x2A, 0x25)


def brod_logo(v, p, u, right):
    a = v.M(3.55)
    if v.ZB + 0.50 <= p.z < v.ZB + 0.75 and a <= u < a + 1.00:
        return (0x44, 0x3A, 0x3E)                            # the red box alone would melt into the red below
    return None


ST.TOWNS.update({
    "tr_ns": dict(body=WHITE, roof=ROOFW, lower=WHITE, skirt=(0.25, BLACK), decal=trebic, disp=(0xEC, 0xEE, 0xE4),
                  front=dict(bumper=WHITE, chin=WHITE, smile=TR_RED, mask=BLACK, corner=BLACK, trim=TR_RED),
                  rear=dict(bumper=BLACK, panel=TR_RED, upper=BLACK)),
    "hb_uw": dict(body=WHITE, roof=ROOFW, lower=WHITE, skirt=(0.50, HB_RED), decal=brod_logo, disp=AMBER,
                  front=dict(bumper=HB_RED, bumper_mid=WHITE, mask=WHITE), rear=dict(bumper=HB_RED, panel=WHITE, upper=WHITE)),
    "hb_sw": dict(body=WHITE, roof=ROOFW, lower=WHITE, skirt=(0.50, HB_RED), decal=brod_logo, disp=AMBER,
                  front=dict(bumper=HB_RED, mask=WHITE), rear=dict(bumper=HB_RED, panel=WHITE, upper=WHITE)),
    "zd_red": dict(body=(0xD7, 0x26, 0x1E), roof=(0xDC, 0x34, 0x2A), lower=(0xD7, 0x26, 0x1E), cant=(0xD7, 0x26, 0x1E), disp=LEDG,
                   front=dict(bumper=(0xD7, 0x26, 0x1E), mask=(0xD7, 0x26, 0x1E)),
                   rear=dict(bumper=(0xD7, 0x26, 0x1E), panel=(0xD7, 0x26, 0x1E), upper=(0xD7, 0x26, 0x1E))),
})

# ---------------------------------------------------------------------- bodies the two modules lack
# the Škoda 28Tr on the Urbino 15 III (photos above): the A/C unit over the cab, the traction fairing, the poles over the tandem
SO.MODELS["28tr"] = DS.mk(DS.U15, kit=[dict(a=0.30, b=1.45, h=0.20, hw=0.70, kind="fair"),
                                       dict(a=2.60, b=8.60, h=0.46, hw=1.04, kind="fair", rf=0.45, rr=0.30)],
                          poles=(9.10, 0.30), polecol="26tr")
# the A/C unit of the Ústí cars stands up over the front dome (photos of 412, 612, 202)
UL_AC = dict(a=0.80, b=2.40, h=0.42, hw=0.72, kind="fair")
SO.MODELS["28tr_ul"] = dict(SO.MODELS["28tr"], kit=[UL_AC] + SO.MODELS["28tr"]["kit"][1:])
SO.MODELS["27tr_ul"] = dict(SO.MODELS["27tr"], kit=[UL_AC] + SO.MODELS["27tr"]["kit"][1:])
UW105_CNG = ST.mk(ST.UW105, pods=[(1.60, 7.20, 0.36, 1.00, ST.FAIR), (9.30, 10.40, 0.20, 0.85, "dark")])
NS12E = ST.mk(H.NS12, pods=[(1.70, 11.75, 0.26, 1.10, ST.FAIR)])
M = H.MODELS
WHITERED = ("white-red", "bílo-červená")


def fam(folder, agency, town, type_, name, like, body, palette, livery, note, lens=None, role=None, engine=None):
    """like: the family whose figures are copied; lens: the section lengths of a solaris_town.py body (None: a sor_town.py body)"""
    return dict(folder=folder, agency=agency, town=town, type=type_, name=name, like=like, body=body, palette=palette, livery=livery,
                note=note, lens=lens, role=role, engine=engine)


T_, B_ = "vehicle-trolleybus/", "vehicle-bus/"
TP = ("MDTeplice", ("MD Teplice", "MD Teplice"))
UL = ("DPUsti", ("DPMÚL", "DPMÚL"))
CH = ("DPChomutov", ("DPCHJ", "DPCHJ"))
JI = ("DPJihlava", ("DPM Jihlava", "DPM Jihlava"))
TPL = ("mdtzlutomodra", "MD Teplice yellow-blue", "MD Teplice žluto-modrá")
ULL = ("dpmulbilocervena", "DPMÚL white-red", "DPMÚL bílo-červená")
CHL = ("dpchjbilomodra", "DPCHJ white-blue", "DPCHJ bílo-modrá")
JIL = ("jihlavakremovocervena", "Jihlava cream-red", "Jihlava krémovo-červená")
TRL = ("trebicbilocervena", "MHD Třebíč white-red", "MHD Třebíč bílo-červená")
HBL = ("havlickuvbrodbilocervena", "MHD Havlíčkův Brod white-red", "MHD Havlíčkův Brod bílo-červená")
BAT = ("partial trolleybus", "parciální trolejbus")

FAMILIES = [
    # ---- Teplice
    fam(T_ + "mdt/30tr", *TP, "30Tr", "Škoda 30Tr SOR", T_ + "dpmp/30tr", M["30tr"], "tp_nb", TPL,
        "Škoda 30Tr SOR of Městská doprava Teplice, eight cars (110-112, 115-119), wires only."),
    fam(T_ + "mdt/32tr", *TP, "32Tr", "Škoda 32Tr SOR", T_ + "dszo/32tr", M["32tr"], "tp_ns", TPL,
        "Škoda 32Tr SOR of Městská doprava Teplice, 16 cars (113, 114, 120-133), all with a traction battery."),
    fam(T_ + "mdt/33tr", *TP, "33Tr", "Škoda 33Tr SOR", T_ + "dszo/33tr", M["33tr"], "tp_ns", TPL,
        "Škoda 33Tr SOR of Městská doprava Teplice, nine cars (221-229), all with a traction battery."),
    fam(T_ + "mdt/28tr", *TP, "28Tr", "Škoda 28Tr Solaris", T_ + "dpmp/28tr", "28tr", "tp_sol", TPL,
        "Škoda 28Tr Solaris, 15 m, of Městská doprava Teplice, six cars (215-220), wires only.", lens=[10]),
    # ---- Ústí nad Labem
    fam(T_ + "dpmul/27tr", *UL, "27Tr", "Škoda 27Tr Solaris", T_ + "dszo/27tr", "27tr_ul", "ul_sol", ULL,
        "Škoda 27Tr Solaris on the Urbino 18 III of DP města Ústí nad Labem, 610-619, wires only.", lens=[8, 6]),
    fam(T_ + "dpmul/27tr_battery", *UL, "27Tr_battery", "Škoda 27Tr Solaris (battery)", T_ + "dszo/27tr", "27trp", "ul_sol4", ULL,
        "Škoda 27Tr Solaris with a traction battery of DP města Ústí nad Labem, 620-628 and 638-670, drawn after 645\\n"
        "on the Urbino 18 IV: battery vehicles, so they may leave the wire.", lens=[8, 6], engine="battery"),
    fam(T_ + "dpmul/28tr", *UL, "28Tr", "Škoda 28Tr Solaris", T_ + "dpmp/28tr", "28tr_ul", "ul_sol", ULL,
        "Škoda 28Tr Solaris, 15 m, of DP města Ústí nad Labem, 18 cars (410-427).", lens=[10]),
    fam(B_ + "dpmul/urbanway_12m_cng", *UL, "Urbanway_12M_CNG", "Iveco Urbanway 12M CNG", B_ + "dpmb/urbanway_12m_cng", ST.UW12_CNG,
        "ul_uw", ULL, "Iveco Urbanway 12M CNG of DP města Ústí nad Labem, 39 buses (64-102)."),
    fam(B_ + "dpmul/urbanway_18m_cng", *UL, "Urbanway_18M_CNG", "Iveco Urbanway 18M CNG", B_ + "dpmb/urbanway_18m_cng", ST.UW18_CNG_,
        "ul_uw", ULL, "Iveco Urbanway 18M CNG of DP města Ústí nad Labem, five buses (806-810)."),
    fam(B_ + "dpmul/sor_ns_18", *UL, "SOR_NS_18", "SOR NS 18", B_ + "dp-most-litvinov/sor_ns_18", ST.MOST_NS18, "ul_ns18", ULL,
        "SOR NS 18 of DP města Ústí nad Labem, six buses of 2024 (811-816)."),
    fam(B_ + "dpmul/sor_ns_12", *UL, "SOR_NS_12", "SOR NS 12", B_ + "pmdp/sor_ns_12", ST.MOST_NS12, "ul_ns12", ULL,
        "SOR NS 12 of DP města Ústí nad Labem, six buses of 2024 (103-108)."),
    fam(B_ + "dpmul/urbino_18_iii_cng", *UL, "Urbino_18_CNG", "Solaris Urbino 18 CNG", B_ + "dpo/solarisurbino18_s3_cng", "u18_3cng",
        "ul_sol_cng", ULL, "Solaris Urbino 18 III CNG of DP města Ústí nad Labem, one bus (805).", lens=[8, 6]),
    # ---- Chomutov - Jirkov
    fam(T_ + "dpchj/27tr", *CH, "27Tr", "Škoda 27Tr Solaris", T_ + "dszo/27tr", "27tr", "ch_sol", CHL,
        "Škoda 27Tr Solaris of DP měst Chomutova a Jirkova, nine cars (027-036 without 035).", lens=[8, 6]),
    fam(T_ + "dpchj/26tr", *CH, "26Tr", "Škoda 26Tr Solaris", T_ + "dszo/26tr", "26tr", "ch_sol", CHL,
        "Škoda 26Tr Solaris of DP měst Chomutova a Jirkova, five cars (109, 110, ...).", lens=[8]),
    fam(B_ + "dpchj/urbino_18_iv_cng", *CH, "Urbino_18_IV_CNG", "Solaris Urbino 18 CNG", B_ + "dpo/solarisurbino18_s4", "u18_4", "ch_sol",
        CHL, "Solaris Urbino 18 IV CNG of DP měst Chomutova a Jirkova, five buses (323-327).", lens=[8, 6]),
    fam(B_ + "dpchj/urbino_18_iii_cng", *CH, "Urbino_18_CNG", "Solaris Urbino 18 CNG", B_ + "dpo/solarisurbino18_s3_cng", "u18_3cng",
        "ch_sol", CHL, "Solaris Urbino 18 III CNG of DP měst Chomutova a Jirkova, one bus (322).", lens=[8, 6]),
    fam(B_ + "dpchj/urbino_12_iv_cng", *CH, "Urbino_12_IV_CNG", "Solaris Urbino 12 CNG", B_ + "dpmo/solaris_urbino_12_iv", "u12_4",
        "ch_sol", CHL, "Solaris Urbino 12 IV CNG of DP měst Chomutova a Jirkova (265-276, 281).", lens=[8]),
    fam(B_ + "dpchj/urbanway_12m_cng", *CH, "Urbanway_12M_CNG", "Iveco Urbanway 12M CNG", B_ + "dpmb/urbanway_12m_cng", ST.UW12_CNG,
        "ch_uw", CHL, "Iveco Urbanway 12M CNG of DP měst Chomutova a Jirkova, three buses (258, 260, 261)."),
    fam(B_ + "dpchj/urbanway_10_5m_cng", *CH, "Urbanway_10_5M_CNG", "Iveco Urbanway 10,5M CNG", B_ + "mdpo/urbanway_10_5m", UW105_CNG,
        "ch_uw", CHL, "Iveco Urbanway 10,5M CNG of DP měst Chomutova a Jirkova, two buses (262, 263)."),
    fam(B_ + "dpchj/sor_nsg_12", *CH, "SOR_NSG_12", "SOR NSG 12", B_ + "mdpo/sor_nsg_12", OT.NSG12, "ch_ns", CHL,
        "SOR NSG 12 of DP měst Chomutova a Jirkova, three buses of December 2026 (283-285); no photograph\\nwas seen, the front is assumed."),
    fam(B_ + "dpchj/sor_nsg_18", *CH, "SOR_NSG_18", "SOR NSG 18", B_ + "mhd-havirov/sor_nsg_18", OT.NSG18, "ch_ns", CHL,
        "SOR NSG 18 of DP měst Chomutova a Jirkova, one bus of December 2026 (328); no photograph was seen,\\nthe front is assumed."),
    # ---- Jihlava
    fam(T_ + "dpmj/32tr_battery", *JI, "32Tr_battery", "Škoda 32Tr SOR (battery)", T_ + "dszo/32tr", M["32tr"], "ji_ns", JIL,
        "Škoda 32Tr SOR with a traction battery of DPM Jihlava, 14 cars (10-16, 23-31 as on the list)."),
    fam(T_ + "dpmj/32tr", *JI, "32Tr", "Škoda 32Tr SOR", T_ + "dpmb/32tr", M["32tr"], "ji_ns", JIL,
        "Škoda 32Tr SOR of DPM Jihlava without a battery, 91-100: wires only.", engine="electric"),
    fam(T_ + "dpmj/tns_12_battery", *JI, "TNS_12_battery", "SOR TNS 12 (battery)", T_ + "dpmb/tns_12", ST.DPMB_TNS12, "ji_ns", JIL,
        "SOR TNS 12 with a traction battery of DPM Jihlava, four cars (20 and on).", engine="battery"),
    fam(T_ + "dpmj/26tr", *JI, "26Tr", "Škoda 26Tr Solaris", T_ + "dpmb/26tr", "26tr", "ji_sol", JIL,
        "Škoda 26Tr Solaris on the Urbino 12 III of DPM Jihlava.", lens=[8]),
    fam(T_ + "dpmj/26tr_iv", *JI, "26Tr_IV", "Škoda 26Tr Solaris IV", T_ + "dpo/26trsolaris", "26trnu", "ji_sol4", JIL,
        "Škoda 26Tr Solaris on the Urbino 12 IV of DPM Jihlava, one car (94).", lens=[8]),
    fam(B_ + "dpmj/sor_nsg_12", *JI, "SOR_NSG_12", "SOR NSG 12", B_ + "mdpo/sor_nsg_12", OT.NSG12, "ji_ns", JIL,
        "SOR NSG 12 of DPM Jihlava, four buses (242 and on)."),
    fam(B_ + "dpmj/citelis_12m_cng", *JI, "Citelis_12M_CNG", "Irisbus Citelis 12M CNG", B_ + "dpmb/citelis_12m_cng", ST.CIT12_CNG,
        "ji_cit", JIL, "Irisbus Citelis 12M CNG of DPM Jihlava, four buses."),
    fam(B_ + "dpmj/urbino_12_iv_cng", *JI, "Urbino_12_IV_CNG", "Solaris Urbino 12 CNG", B_ + "dpmo/solaris_urbino_12_iv", "u12_4",
        "ji_sol4", JIL, "Solaris Urbino 12 IV CNG of DPM Jihlava, two buses (237, ...).", lens=[8]),
    fam(B_ + "dpmj/urbanway_10_5m_cng", *JI, "Urbanway_10_5M_CNG", "Iveco Urbanway 10,5M CNG", B_ + "mdpo/urbanway_10_5m", UW105_CNG,
        "ji_uw", ("jihlavakremova", "Jihlava cream", "Jihlava krémová"), "Iveco Urbanway 10,5M CNG of DPM Jihlava, one bus (240)."),
    # ---- Třebíč, Havlíčkův Brod, Žďár nad Sázavou
    fam(B_ + "mhd-trebic/sor_ns_12", "MHDTrebic", ("MHD Třebíč", "MHD Třebíč"), "SOR_NS_12", "SOR NS 12", B_ + "pmdp/sor_ns_12",
        ST.MOST_NS12, "tr_ns", TRL, "SOR NS 12 of BORS Břeclav on the town lines of Třebíč, 15 buses of 2024."),
    fam(B_ + "mhd-trebic/sor_ns_12_electric", "MHDTrebic", ("MHD Třebíč", "MHD Třebíč"), "SOR_NS_12_electric", "SOR NS 12 electric",
        B_ + "dpmhk/sor_ns_12_electric", NS12E, "tr_ns", TRL,
        "SOR NS 12 electric of BORS Břeclav on the town lines of Třebíč, ten buses of 2024 (EL0 81CZ - EL0 90CZ)."),
    fam(B_ + "mhd-havlickuv-brod/urbanway_12m", "MHDHavlickuvBrod", ("MHD Havlíčkův Brod", "MHD Havlíčkův Brod"), "Urbanway_12M",
        "Iveco Urbanway 12M", B_ + "mdpo/urbanway_12m", ST.UW12, "hb_uw", HBL,
        "Iveco Urbanway 12M of Technické služby Havlíčkův Brod, six buses (13-17, 20)."),
    fam(B_ + "mhd-havlickuv-brod/streetway_12m", "MHDHavlickuvBrod", ("MHD Havlíčkův Brod", "MHD Havlíčkův Brod"), "Streetway_12M",
        "Iveco Streetway 12M", B_ + "mhd-krnov/streetway_12m", ST.SW12, "hb_sw", HBL,
        "Iveco Streetway 12M of Technické služby Havlíčkův Brod, two buses (18, 19)."),
    fam(B_ + "mhd-havlickuv-brod/citelis_12m", "MHDHavlickuvBrod", ("MHD Havlíčkův Brod", "MHD Havlíčkův Brod"), "Citelis_12M",
        "Irisbus Citelis 12M", B_ + "mdpo/citelis_12m", ST.CIT12, "hb_uw", HBL,
        "Irisbus Citelis 12M of Technické služby Havlíčkův Brod, one bus (12): seen only under an advert,\\nso it wears the paint of the others."),
    fam(B_ + "mhd-zdar/urbanway_12m", "MHDZdar", ("MHD Žďár", "MHD Žďár"), "Urbanway_12M", "Iveco Urbanway 12M", B_ + "mdpo/urbanway_12m",
        ST.UW12, "zd_red", ("cervena", "red", "červená"),
        "Iveco Urbanway 12M of ZDAR on the town lines of Žďár nad Sázavou, two buses all in red (busphoto 616478)."),
]


def vehicles(f):
    """the vehicles block of the family f is like, with f's type in the ids"""
    s = open(os.path.join(REPO, f["like"], "family.yaml"), encoding="utf-8").read()
    old = re.search(r'^type: "(.+)"', s, re.M).group(1)
    blk = re.search(r"^vehicles:\n(.*?)^liveries:", s, re.M | re.S).group(1)
    n = blk.count("- id:")
    if n > f_sections(f):                                # a family of single buses (12M and 12M CNG): the first one
        blk = "  - id:" + blk.split("  - id:")[1]
    blk = re.sub(r'\n +display_id: ".*?"', "", blk)
    k = [0]

    def ident(m):
        k[0] += 1
        sec = "" if f_sections(f) == 1 else "-" + "AB"[k[0] - 1]
        return f'  - id: "{f["type"]}{sec}"\n    display_id: "{f["name"]}"'
    blk = re.sub(r'  - id: "(.+?)"', ident, blk)
    if f_sections(f) == 2:
        a, b = blk.split("  - id:")[1:]
        a = re.sub(r'next: \[.*?\]', f'next: ["{f["type"]}-B"]', a)
        b = re.sub(r'prev: \[.*?\]', f'prev: ["{f["type"]}-A"]', b)
        blk = "  - id:" + a + "  - id:" + b
    if f["engine"]:
        blk = re.sub(r"engine_type: \w+", "engine_type: " + f["engine"], blk)
    assert old and "loaded_row" not in blk, f["folder"]
    return blk.rstrip("\n") + "\n"


def f_sections(f):
    if f["lens"]:
        return len(f["lens"])
    return len(f["body"].get("cu") or [8])


def yaml_text(f):
    slug, en, cs = f["livery"]
    src = "tools/busrender/" + ("dpo_solaris.py" if f["lens"] else "dpmhk.py")
    note = ["# " + x for x in f["note"].split("\\n")]
    return "\n".join([
        f'agency: {f["agency"]}', f'type: "{f["type"]}"',
        "# Sprites carry their own lane placement, so no extra shift.", "image_offset: [0, 0]",
        "# Windows light up at night only while passengers are aboard.", "windows_lit_when_loaded: true", "copyright: vojtechzicha", "",
        "display:", f'  agency_en: "{f["town"][0]}"', f'  agency_cs: "{f["town"][1]}"', f'  family_en: "{f["name"]}"', f'  family_cs: "{f["name"]}"', "",
        *note, f'# Figures as {f["like"]}. Sprite: original box-model render (vojtechzicha), the body of',
        f"# {src} painted by tools/busrender/more_towns.py.", "# Generated by tools/busrender/more_towns.py --yaml.", "",
        "vehicles:", vehicles(f), "liveries:", f"  - color: {slug}", f'    name_en: "{en}"', f'    name_cs: "{cs}"']) + "\n"


def main(argv):
    prev = argv[argv.index("--preview") + 1] if "--preview" in argv else None
    names = [a for a in argv if not a.startswith("--") and a != prev]
    for f in FAMILIES:
        key = f["folder"].split("/", 1)[1]
        if names and key not in names and key.split("/")[0] not in names:
            continue
        d = os.path.join(REPO, *f["folder"].split("/"))
        os.makedirs(os.path.join(d, "sprites"), exist_ok=True)
        rows = SO.build(f["body"], f["palette"], f["lens"]) if f["lens"] else ST.build(f["body"], f["palette"])
        sheet = H.save_rows(rows, os.path.join(d, "sprites", f["livery"][0] + ".png"))
        if "--yaml" in argv:
            with open(os.path.join(d, "family.yaml"), "w", encoding="utf-8", newline="\n") as fh:
                fh.write(yaml_text(f))
        if prev:
            os.makedirs(prev, exist_ok=True)
            H.preview(sheet, os.path.join(prev, key.replace("/", "-") + ".png"))
        print(key, len(rows))


if __name__ == "__main__":
    main(sys.argv[1:])

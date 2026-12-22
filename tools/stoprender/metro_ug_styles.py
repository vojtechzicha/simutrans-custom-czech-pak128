"""The looks of Prague's underground stations (see metro_ug.py): cladding, pylons,
floor and fittings of each style, after the Wikimedia Commons photographs of the
station named. Colours are read off those photos, a little lighter, since the
game shows the drawing small and the photos are dark.
"""
from __future__ import annotations


def build(k):
    """The styles, given the module metro_ug (its claddings are the vocabulary)."""
    B, P, V, L, M = k.bubbles, k.panels, k.staves, k.lenses, k.marble
    CH = 0xBBA672                       # line A's champagne aluminium
    S = {}

    # ---------------------------------------------------------------- line A, mined 1978 / 1980
    # rows of domes from the foot of the wall up; the colour band sits at eye level
    S["hradcanska"] = dict(section="naves", line="A", clad=B([0xE0A93A, 0xEE7A2A, 0xE2582A, 0xDDA844], CH),
                           pylon=(214, 212, 206), floor_c=(140, 138, 136), end=0xB79A55, trim=0xE2602A)
    S["malostranska"] = dict(section="naves", line="A", clad=B([CH, 0x2F9A56, 0x1E8A4C, 0x86A862], CH, dish=True),
                             pylon=(122, 126, 136), floor_c=(172, 166, 160), stripe=("across", 0x8C8684), end=0xA8965F, trim=0x1E7F48)
    S["staromestska"] = dict(section="naves", line="A", clad=B([0xE8B0A4, 0xDA3A36, 0xCE2A2C, CH], CH),
                             pylon=(226, 222, 212), floor_c=(190, 176, 160), end=0xB09B62, trim=0xCE2A2C)
    S["mustek_a"] = dict(section="naves", line="A", clad=B([0xE4CC5A, 0xF2D028, 0xF6DA1E, 0xE8D070], 0xC9BC8C, dish=True),
                         pylon=(134, 106, 84), n=5, size=(0.085, 0.085), floor_c=(168, 164, 160), end=0xC2AF6A, trim=0xF2D028, cap=(158, 134, 112))
    S["muzeum_a"] = dict(section="naves", line="A", clad=B([0x9A6A44, 0x74452A, 0x653A24, 0x8A5C3C], 0xA48A62),
                         pylon=(218, 212, 198), floor_c=(134, 130, 126), end=0x7A5436, trim=0x4A2C1C)
    S["namesti_miru"] = dict(section="naves", line="A", clad=B([CH, 0x2A78B0, 0x1C5C94, 0x3C84B8, 0x3C84B8], CH),
                             pylon=(74, 78, 86), rail=(226, 230, 234), floor_c=(168, 164, 160), end=0x2A6C9C, trim=0xBBA672, cap=(150, 150, 150))
    S["jiriho_z_podebrad"] = dict(section="naves", line="A", clad=B([CH, 0x1C7480, 0x17505E, 0x3A8C90], CH, dish=True),
                                  pylon=(196, 166, 124), floor_c=(150, 144, 138), end=0xD8D4CC, trim=0x1C6E78)
    S["flora"] = dict(section="naves", line="A", clad=B([0xB8505A, 0xA8243C, 0x941C36, 0xB03C4C], CH),
                      pylon=(178, 172, 168), floor_c=(158, 152, 148), end=0xA2465A, trim=0x741428)
    S["zelivskeho"] = dict(section="naves", line="A", clad=B([0xB9763A, 0xA65C2C, 0x9A5228, 0xB9763A], 0x9C6A42),
                           pylon=(196, 192, 182), pylon_clad=None, floor_c=(200, 178, 150), end=0x7E4028, trim=0x4E3426, cap=(110, 84, 62))
    # line A's extension of 2015: red enamel with the dark green name band, white lamellas
    red = P([(6.5, 0xC62F2C), (9.0, 0x1F4F50), (13.5, 0xCF3A34), (99, 0xE4E2DE)], pa=1 / 4, plinth=0x4A4340)
    S["veleslavin"] = dict(section="naves", line="A", clad=red, pylon=(188, 190, 192), n=2, size=(0.12, 0.06), floor_c=(214, 208, 202),
                           end=0xDAD8D4, trim=0xC62F2C, tube=0x01DD01, cap=(206, 206, 204))
    S["petriny"] = dict(section="vault", line="A", clad=P([(6.5, 0xB83A24), (9.0, 0x20484C), (13.0, 0xC2452A), (99, 0xEDEBE6)], pa=1 / 4),
                        floor_c=(228, 224, 214), stripe=("checks", 0x5C5450), end=0xE2E0DA, trim=0xB83A24, tube=0x01DD01)

    # ---------------------------------------------------------------- line A, cut and cover
    S["dejvicka"] = dict(section="hall", line="A", clad=V([0xC9BE62, 0x3F7040, 0x4A2E22, 0x8E4228, 0xA8923A, 0xF0EDE0, 0xD2C66A, 0x3A2A20,
                                                          0x6E4A24, 0xC9BE62, 0xF0EDE0, 0x4A2E22, 0x3F7040, 0xA8923A, 0x8E4228, 0xE6DFB8]),
                         floor_c=(170, 164, 158), end=0x4E423A, trim=0x2E2824)
    S["skalka"] = dict(section="hall", line="A", clad=V([0xEDE6D8, 0xEDE6D8, 0x2E62B4, 0x3A2A26, 0xEDE6D8, 0x2E62B4, 0xEDE6D8, 0xEDE6D8,
                                                        0x3A2A26, 0x2E62B4, 0xEDE6D8, 0xEDE6D8, 0x2E62B4, 0xEDE6D8, 0x3A2A26, 0x2E62B4], top=0x2C3450, ztop=15.5),
                       columns=dict(n=2, size=(0.07, 0.07), c=0.2, color=(202, 206, 212), round_=True, rail=None, cap=(170, 172, 176)),
                       floor_c=(218, 206, 180), end=0xD8CDB4, trim=0x2E62B4)

    S["strasnicka"] = dict(section="hall", line="A", clad=V([0x5A3426, 0x4C2A20, 0x64402E, 0x4C2A20], pa=1 / 14, top=0x2A2624, ztop=15.5),
                           floor_c=(204, 188, 164), end=0x6A4A38, trim=0x2E2220, bench=(110, 72, 50))

    # ---------------------------------------------------------------- line B
    # Můstek B and Florenc B: columns instead of pylons, a pale tube; beige ceramic at the one,
    # tiles in all browns at the other
    S["florenc_b"] = dict(section="naves", line="B", clad=k.tiles([0x8A7050, 0x5E4632, 0xA89270, 0x74583E, 0x4C3A2C, 0x94805E], 0xEFEBE0),
                          pylon=(168, 146, 106), n=4, size=(0.11, 0.11), rail=(70, 62, 56), floor_c=(150, 138, 126), end=0xE4DFD2, trim=0x6A4E36, tube=0xE3E3FF,
                          cap=(150, 134, 106), round_=True)
    S["mustek_b"] = dict(section="naves", line="B", clad=P([(7.6, 0xECE8DE), (10.6, [0xBFA784, 0xB49A76, 0xC8B290]), (99, 0xF0ECE2)], pa=1 / 9, plinth=0x4A4038),
                         pylon=(196, 172, 138), n=4, size=(0.1, 0.1), rail=(86, 74, 66), floor_c=(178, 160, 146), end=0xDCD4C4, trim=0xB49A76, tube=0xFFFF53,
                         cap=(172, 154, 130), round_=True)
    S["andel"] = dict(section="naves", line="B", clad=P([(12.5, [0xC07A62, 0xB86E58, 0xC6826C]), (99, 0xEDE6D6)], pa=1 / 7, plinth=0x4E3A32),
                      pylon=(232, 230, 224), n=4, size=(0.15, 0.11), floor_c=(206, 202, 196), stripe=("squares", 0xB2644E), end=0xDEDAD0, trim=0xB86E58, cap=(196, 194, 188))
    S["karlovo_namesti"] = dict(section="naves", line="B", clad=L(0x6E7E70, 0xDCC48C, z0=4.5, z1=13.5, pa=1 / 18, pz=1.5, plinth=0x3A3A34, shine=0xC8D6C6),
                                pylon=(158, 170, 160), floor_c=(168, 150, 122), end=0xD0B070, trim=0x6E7E70, tube=0xFFFF53, rail=(222, 226, 226))
    S["namesti_republiky"] = dict(section="naves", line="B", clad=L(0x7A4420, 0xEAE4D6, z0=6.5, z1=13.6, pa=1 / 12, pz=2.35), n=4, size=(0.12, 0.1),
                                  pylon=(96, 58, 38), floor_c=(190, 164, 126), end=0x6E4028, trim=0xE0A850, tube=0xFFFF53, cap=(140, 110, 90))
    S["narodni_trida"] = dict(section="naves", line="B", clad=P([(5.5, 0x6A3E22), (10.0, 0xE0A41E), (11.6, 0xF2CE4A), (14.5, 0xDC9C1A), (99, 0xF0EAD8)], pa=1 / 8),
                              pylon=(222, 164, 38), floor_c=(172, 164, 152), end=0xE4C46A, trim=0x8A5A20, tube=0xFFFF53, cap=(176, 150, 100))
    S["krizikova"] = dict(section="naves", line="B", clad=P([(7.4, 0x96261C), (10.2, 0xC2A474), (13.6, 0x96261C), (99, 0xEFE2C2)], pa=1 / 6, plinth=0x4A2420),
                          pylon=(150, 44, 34), floor_c=(176, 154, 128), end=0xD8C49A, trim=0x96261C, tube=0xFFFF53, cap=(150, 112, 98))
    S["invalidovna"] = dict(section="naves", line="B", clad=P([(13.0, [0xE4ECEA, 0xD6E0E0]), (99, 0xF4EDDC)], pa=1 / 8, plinth=0x565A5C),
                            pylon=(206, 220, 220), floor_c=(150, 136, 124), end=0xE6DEC8, trim=0xB8C6C8, tube=0xE3E3FF, cap=(176, 182, 182))
    # as reopened in March 2026: black glass on the walls, steel pylons, a white vault
    S["ceskomoravska"] = dict(section="naves", line="B", clad=P([(8.0, [0x232833, 0x2C3442]), (9.2, 0xAEB6C0), (13.6, [0x2C3442, 0x232833]), (99, 0xF4F4F2)], pa=1 / 6, plinth=0x3A3E46),
                              pylon=(168, 174, 184), floor_c=(212, 214, 218), end=0xE4E6E8, trim=0x232833, cap=(48, 58, 76),
                              pylon_clad=lambda ctx, ac: k.np.where((k.np.abs(ctx.a - ac) < 0.045)[:, None], k.rgb(0x23364E), k.rgb(0xC0C6CE)))
    S["vysocanska"] = dict(section="naves", line="B", clad=P([(6.5, 0x2E4E96), (12.5, [0x7FA6D2, 0x8DB2DA]), (14.5, 0x2E4E96), (99, 0xF0ECE0)], pa=1 / 8, plinth=0x3A3E48),
                           pylon=(112, 148, 192), floor_c=(172, 152, 128), end=0x9DB8D6, trim=0x2E4E96, cap=(120, 134, 156))
    S["hloubetin"] = dict(section="naves", line="B", clad=P([(9.5, [0x2A4C9C, 0x2A4C9C, 0x4C78C0, 0xF0EEE6, 0x2A4C9C, 0x4C78C0]), (11.5, 0x4FA64A), (13.5, 0xF0CC2E), (99, 0xF2EAD0)], pa=1 / 12, plinth=0x6A5C4C),
                          pylon=(240, 236, 224), floor_c=(200, 176, 136), end=0xECE4CC, trim=0x4FA64A)
    S["jinonice"] = dict(section="naves", line="B", clad=k.ribs(0x6A3E30, 0xD6CCC0, z1=14.0, top=0xEEE8DA, band=(8.0, 10.2, 0x2A2220)),
                         pylon=(86, 54, 44), floor_c=(196, 186, 174), end=0xE8E0CE, trim=0xF0AC1E, cap=(230, 166, 40))
    S["radlicka"] = dict(section="hall", line="B", clad=P([(9.5, 0x2F5E50), (11.2, 0xCFCBB8), (99, 0x3A6C5C)], pa=1 / 7, plinth=0x26302C),
                         floor_c=(192, 180, 158), end=0x3A6656, trim=0xE4B040, soffit=(232, 184, 76), tube=0xFFFF53)
    S["palmovka"] = dict(section="hall", line="B", clad=P([(6.0, 0xF0F0EC), (6.9, 0xC83A2E), (12.0, 0xF0F0EC), (12.9, 0xC83A2E), (99, 0xE88A2E)], pa=1 / 8, plinth=0x3E3A3A),
                         floor_c=(158, 150, 146), end=0xE4E0D8, trim=0xC83A2E, soffit=(236, 220, 176), bench=(196, 62, 44))
    S["smichovske_nadrazi"] = dict(section="hall", line="B", clad=V([0xB4AA96, 0xBDB4A2, 0xA99F8C, 0xBDB4A2], pa=1 / 14, plinth=0x3A3632), h=23.0,
                                   gallery=(222, 222, 216), floor_c=(192, 190, 184), end=0xBDB6A6, trim=0xF0C02E, bench=(150, 62, 50))
    S["stodulky"] = dict(section="hall", line="B", clad=P([(9.0, [0x2E46A0, 0x3A54B0]), (10.5, 0xD8DCE4), (99, 0x2A3E8C)], pa=1 / 9, plinth=0x20243A),
                         columns=dict(n=2, size=(0.085, 0.085), c=0.2, color=(44, 50, 148), round_=True, rail=(214, 218, 224), cap=(120, 124, 176)),
                         floor_c=(200, 198, 200), end=0x4A5A9C, trim=0xF0AC1E)
    S["zlicin"] = dict(section="hall", line="B", clad=k.windows(0x7A4A34, 0xA9D0E2, 0xF0EFEA), columns=dict(n=2, size=(0.075, 0.075), c=0.2, color=(136, 78, 176), round_=True, rail=None, cap=(170, 130, 196)),
                       floor_c=(176, 156, 134), end=0xCFC8BC, trim=0x884EB0, bench=(126, 74, 48))

    S["nove_butovice"] = dict(section="hall", line="B", clad=P([(6.4, [0x7A5C44, 0x6C503A]), (9.7, [0x6C503A, 0x826448]), (13.0, [0x7A5C44, 0x6C503A]), (15.6, [0x6C503A, 0x826448]), (99, 0x2E2824)], pa=1 / 14, plinth=0x2E2824),
                              floor_c=(204, 178, 148), end=0x8A6A50, trim=0xE8803A, soffit=(240, 146, 72), bench=(110, 72, 50))

    # ---------------------------------------------------------------- line C
    S["ip_pavlova"] = dict(section="hall", line="C", clad=M(0xE6E2D4, 0x3E4240, split=6.0, relief=0.03, strip=0x2A2C2C),
                           columns=dict(n=2, size=(0.1, 0.1), c=0.2, color=(62, 72, 68), round_=True, rail=None, cap=(110, 116, 112)),
                           floor_c=(196, 192, 174), end=0xCFCABA, trim=0x3E4844, bench=(176, 116, 60))
    S["mramor"] = dict(section="hall", line="C", clad=M(0xE2DDCF, 0x5E615E, split=6.2, relief=0.07, strip=0x3A3C3A),
                       floor_c=(202, 198, 188), stripe=("edge", 0x8E8C86), end=0xCFCABC, trim=0x5E615E)
    S["kacerov"] = dict(section="hall", line="C", clad=M(0xE6E1D4, 0x8A8A84, split=5.4, relief=0.05, strip=0x4A4A48),
                              columns=dict(n=2, size=(0.115, 0.1), c=0.2, color=(228, 224, 212), rail=(62, 58, 56), cap=(184, 180, 170)),
                              floor_c=(186, 180, 168), end=0xD4CFC2, trim=0x8A8A84)
    S["keramika"] = dict(section="hall", line="C", clad=V([0xA88646, 0xB4924E, 0x9C7A3E, 0xB08E50, 0xA4823F], pa=1 / 11, top=0x3E3428, ztop=15.0),
                         floor_c=(214, 204, 184), end=0x8E7442, trim=0x4A3A26, bench=(116, 74, 50))
    S["holesovice"] = dict(section="hall", line="C", clad=k.planks(0xD2A468, 0xBA8A50, 0x4A2E22), floor_c=(196, 190, 188), end=0xA87A4A, trim=0x4A2E22, bench=(110, 68, 48))
    S["hlavni_nadrazi"] = dict(section="side", line="C", clad=M(0xDCCFA8, None, relief=0.04, strip=0x8A7A56), columns=dict(n=2, size=0.1, color=(84, 62, 46), h=9.0),
                               floor_c=(210, 196, 158), end=0xB4A67E, trim=0x54402E)
    S["prosek"] = dict(section="side", line="C", clad=P([(6.5, 0xE4E8EC), (13.0, [0x2350B0, 0x2A5CBE]), (14.5, 0xE03A34), (99, 0x1C3E8C)], pa=1 / 6, plinth=0x6E6A66), h=22.0,
                       columns=dict(n=3, size=0.06, color=(182, 186, 192), h=9.0), floor_c=(206, 186, 156), stripe=("across", 0x7A6E62), end=0x3E5EA0, trim=0xE03A34, tube=0xFF211D, bench=(120, 70, 50))
    S["kobylisy"] = dict(section="vault", line="C", clad=P([(5.5, 0xDADCDC), (7.6, 0xE88828), (9.8, 0x34302E), (12.4, 0xF0962E), (99, 0xD9DEE4)], pa=1 / 8, plinth=0x4A4A4C),
                         floor_c=(222, 188, 138), end=0xC6CCD4, trim=0xE88828, tube=0xFF211D, ribs=(150, 156, 164))
    S["ladvi"] = dict(section="hall", line="C", clad=P([(6.0, 0x9AA4AE), (8.0, 0xD8433A), (12.5, [0xD2D8DE, 0xC6CED6]), (99, 0x8E98A4)], pa=1 / 7, plinth=0x44484E),
                      columns=dict(n=3, size=(0.065, 0.065), c=0.2, color=(214, 218, 224), round_=True, rail=None, cap=(178, 182, 188)),
                      floor_c=(204, 200, 196), stripe=("across", 0x8A8E94), end=0xB4BCC4, trim=0xD8433A, tube=0xFF211D)
    S["letnany"] = dict(section="hall", line="C", clad=P([(6.5, 0xDADDE2), (9.2, 0xB43A34), (12.0, 0xDADDE2), (99, 0x8A5E54)], pa=1 / 6, plinth=0x5A5454),
                        columns=dict(n=2, size=(0.085, 0.085), c=0.2, color=(196, 192, 192), round_=True, rail=(110, 74, 60), cap=(160, 156, 156)),
                        floor_c=(218, 198, 172), stripe=("edge", 0xA87864), end=0xC8C0BC, trim=0xB43A34)

    # ---------------------------------------------------------------- for any station, any line
    S["obecna"] = dict(section="hall", line="-", clad=P([(9.0, 0xC9C6BE), (10.4, 0x5E6A78), (99, 0xD6D3CB)], pa=1 / 6, plinth=0x54524E),
                       floor_c=(186, 184, 180), end=0xBDB9B0, trim=0x5E6A78, stair=False)
    return S

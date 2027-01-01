"""The working list of every bus and trolleybus body: which are measured on photographs and laid over them. `python tools/blendrender/measure/buslist.py` writes BUSES.md from the tables and from STATE.
Owner, 1 January 2027: "If there exists a photo you match it. … set up a list of all buses, cover them, apply liveries, render." A body ships only when every column of it is filled."""
import collections,os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.dirname(H),H]
# body: (title, faces, test on (face, length, doors, gas, high)); STATE: photographs of the right side, left side, front, rear; measured; laid over; liveries checked; rendered
BODIES=[("SOR NB 12 / 18, NBG, 30Tr, 31Tr, TNB","nb"),("SOR NS 12 / 18, NSG, ENS, 32Tr, 33Tr, TNS","ns"),("SOR NC 18","nc"),("SOR EBN 8 / 9,5 / 10,5 / 11","ebn"),("SOR CN, CNG, BN, BNG, C, CG","cn"),("SOR ICN, ICNG","icn"),("SOR ICNG of 2025","icn25"),
 ("Iveco Crossway LE LINE / LE CITY, LINE, PRO (2013)","cw"),("Iveco Crossway with the face of 2024","cw24"),("Irisbus Crossway, Crossway LE","irb"),("Iveco Urbanway, E-Way, 35Tr","uw1 uw2"),("Irisbus Citelis, Citybus, 24Tr, 25Tr","cit"),("Iveco Streetway","sw"),
 ("Solaris Urbino III, Trollino, 26Tr, 27Tr, 28Tr, Alpino","sol3"),("Solaris Urbino IV, 26Tr, 27Tr, 24 m, Perun","sol4"),("Temsa Avenue, 36Tr, E'City","tm"),("Setra S 4xx LE, S 417 / 419 UL, S 415 H","se4"),("Setra S 5xx LE","se5"),("Setra GT-HD","gt"),("Setra ComfortClass 500 HD","gt5"),("Setra S 431 / 531 DT","dt"),
 ("MAN Lion's City 2018 (12C, 12E, 10E, 18C)","man3"),("MAN Lion's City A21 / A23, EL 293, NL 273, G, L, Ü","man2"),("MAN Lion's Intercity LE","mil"),("MAN Lion's Regio","lr"),("MAN Lion's Coach","lc"),("Mercedes-Benz Citaro O 530, Conecto","cio"),("Mercedes-Benz Citaro C2","c2"),("Mercedes-Benz Intouro, Integro","mb"),("Mercedes-Benz Tourismo","to"),
 ("Scania Citywide LF / LE / Suburban","sc"),("Scania Interlink","il"),("Iveco / Irisbus Evadys, Magelys","ev"),("Irisbus Arway","arw"),("Karosa Axer, Recreo","axer"),("Irizar i4, i6S","iz"),("Irizar i8, PB","iz8"),("Neoplan Tourliner, Jetliner","tl"),("VDL Futura","fut"),("Beulas Aura","bl"),("Otokar Vectio U LE","vec"),
 ("Isuzu NovoCiti Life, Citibus","novo"),("BMC Neocity","neoc"),("BMC Procity, VDL MidCity","bmc"),("Temsa MD9 LE","md9"),("Rošero First, Cytios","ros"),("Dekstra LE 37 / LF 38, Stratos","dek"),("Mercedes-Benz Sprinter, Iveco Daily, Renault Master","spr"),("Peugeot Expert","vw"),("Volvo 7900","v79"),("Ekova Electron 12","eko"),("Unvi Urbis 2.5 DD","urb"),("Bozankaya SNG 12T","boz"),("Škoda 21Tr","tr21")]
STATE={
 "cw":dict(right="LE LINE 12M: Všechovice 6; 10,8M: Chlumec n. C. Sokolovna 2 (04)",left="LE LINE 12M: Všechovice 3; 10,8M: Dolný Kubín 03",front="Všechovice 4, 5",rear="Všechovice 1, 2",measured="LE LINE 12M, 10,8M (±2-8 cm); open: LE CITY 10,8 / 12 / 13 / 14,5, LE LINE 13 / 14,5, NP, hybrid, elec, LINE and PRO 10,8 / 12 / 13",over="LE LINE 12M, 10,8M",paints="",rendered=""),
}
def table():
    from families import FAMILIES as F; import reg_data,reg_hand,bus_data as D
    A={**reg_data.REG_USE,**reg_hand.REG_HAND}; V=collections.defaultdict(lambda:collections.defaultdict(list))
    for k,f in F.items():
        if f.get("mode") not in("bus","trolleybus"): continue
        for l in f["liveries"]:
            if f["script"]=="regio.py": q=A[f"{k}/{l}"][0]; V[q[0]][(q[1],len(q[3]),"CNG" if q[6] else "","high floor" if q[7] else "")].append(f"{k}/{l}")
            elif f["script"]=="buses.py": u=D.USE.get(f"{k}/{l}"); u and V[u[0]][(D.VAR[u[1][0]]["B"],len(D.VAR[u[1][0]]["DR"]),u[1][0],"")].append(f"{k}/{l}")
            else: V["ns"][(k.split("/")[1],"","","")].append(f"{k}/{l}")
    return V
if __name__=="__main__":
    V=table(); o=["# Buses and trolleybuses: what is matched against photographs","","Written by `tools/blendrender/measure/buslist.py`. A body is done when it was measured on photographs of both sides, front and rear and the model laid over them. \"none\" = looked for, no photograph found.","","| Body | variants | liveries | right side | left side | front | rear | measured | laid over | paints | rendered |","| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for t,fs in BODIES:
        n=[x for f in fs.split() for x in V[f]]; s=STATE.get(fs.split()[0],{}); o.append(f"| {t} | {len(n)} | {sum(len(V[f][x]) for f in fs.split() for x in V[f])} | "+" | ".join(s.get(c,"") for c in ("right","left","front","rear","measured","over","paints","rendered"))+" |")
    open(H+"/BUSES.md","w",encoding="utf-8").write("\n".join(o)+"\n"); print(len(BODIES),"bodies",sum(len(V[f]) for f in V),"variants; not in the list:",set(V)-{f for _,fs in BODIES for f in fs.split()})

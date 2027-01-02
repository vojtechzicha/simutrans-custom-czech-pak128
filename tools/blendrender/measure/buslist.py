"""The working list of every bus and trolleybus body and what it was measured on. `python tools/blendrender/measure/buslist.py` writes BUSES.md from the tables and from STATE.
The owner, 1 January 2027: If there exists a photo you match it. Set up a list of all buses, cover them, apply liveries, render."""
import ast,collections,os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.dirname(H),H]
# body: (title, its faces)
BODIES=[("SOR NB 12 / 18, NBG, 30Tr, 31Tr, TNB","nb"),("SOR NS 12 / 18, NSG, ENS, 32Tr, 33Tr, TNS","ns"),("SOR NC 18","nc"),("SOR EBN 8 / 9,5 / 10,5 / 11","ebn"),("SOR CN, CNG, BN, BNG, C, CG","cn"),("SOR ICN, ICNG","icn"),("SOR ICNG of 2025","icn25"),
 ("Iveco Crossway LE LINE / LE CITY, LINE, PRO (2013)","cw"),("Iveco Crossway with the face of 2024","cw24"),("Irisbus Crossway, Crossway LE","irb"),("Iveco Urbanway, E-Way, 35Tr","uw1 uw2 ew"),("Irisbus Citelis, Citybus, 24Tr, 25Tr","cit"),("Iveco Streetway","sw"),
 ("Solaris Urbino III, Trollino, 26Tr, 27Tr, 28Tr, Alpino","sol3"),("Solaris Urbino IV, 26Tr, 27Tr, 24 m, Perun","sol4"),("Temsa Avenue, 36Tr, E'City","tm"),("Setra S 4xx LE, S 417 / 419 UL, S 415 H","se4"),("Setra S 5xx LE","se5"),("Setra GT-HD","gt"),("Setra ComfortClass 500 HD","gt5"),("Setra S 431 / 531 DT","dt"),
 ("MAN Lion's City 2018 (12C, 12E, 10E, 18C)","man3"),("MAN Lion's City A21 / A23, EL 293, NL 273, G, L, Ü","man2"),("MAN Lion's Intercity LE","mil"),("MAN Lion's Regio","lr"),("MAN Lion's Coach","lc"),("Mercedes-Benz Citaro O 530, Conecto","cio"),("Mercedes-Benz Citaro C2","c2"),("Mercedes-Benz Intouro, Integro","mb"),("Mercedes-Benz Tourismo","to"),
 ("Scania Citywide LF / LE / Suburban","sc"),("Scania Interlink","il"),("Iveco / Irisbus Evadys, Magelys","ev"),("Irisbus Arway","arw"),("Karosa Axer, Recreo","axer"),("Irizar i4, i6S","iz"),("Irizar i8, PB","iz8"),("Neoplan Tourliner, Jetliner","tl"),("VDL Futura","fut"),("Beulas Aura","bl"),("Otokar Vectio U LE","vec"),
 ("Isuzu NovoCiti Life","novo"),("Isuzu Citibus","cbus"),("BMC Neocity and Procity, VDL MidCity, Solaris Alpino","neoc bmc"),("Temsa MD9 LE","md9"),("Rošero First","ros"),("Vehixel Cytios 4","cyt"),("Dekstra LE 37 / LF 38, Stratos","dek"),("Mercedes-Benz Sprinter, Iveco Daily, Renault Master","spr"),("Peugeot Expert","vw"),("Volvo 7900","v79"),("Ekova Electron 12","eko"),("Unvi Urbis 2.5 DD","urb"),("Bozankaya SNG 12T","boz"),("Škoda 21Tr","tr21")]
# The makers' sheets are the best source: tplitalia.it/produttori/<maker>.php (side, front and rear drawn to scale, read with drawing.py), sor.cz/wp-content/uploads/2017/09/*_LoRes.pdf (lengths, axles, doors on the seating plans), the facts sheets of setra-bus.com and mercedes-benz-bus.com.
# body (its first face): the measuring scripts, whose heads name sheets and photographs; what was looked for and not found, or is assumed
STATE={
 'nb':('sor_nb', ''),
 'ns':('', 'the head of `sor_ns.py` names the photographs and what was not seen'),
 'nc':('sor_nc18', 'window posts after the NB 18'),
 'ebn':('sor_ebn', 'the door side of the EBN 8 and 11'),
 'cn':('sor_cn sor_c', ''),
 'icn':('sor_icn', 'the 12,3: half a metre longer behind the door, as with the CN'),
 'icn25':('sor_icn', 'the face of 2025'),
 'cw':('crossway_le_line crossway_le_line_12s crossway_le_line_13 crossway_le_line_108 crossway_le_line_145 crossway_le_city_12 crossway_line_13', ''),
 'cw24':('crossway_2024', ''),
 'irb':('irisbus_le irisbus_line', ''),
 'uw1':('urbanway eway', ''),
 'cit':('citelis', ''),
 'sw':('streetway', ''),
 'sol3':('solaris3', 'the doors of the Urbino 15 LE'),
 'sol4':('solaris3', "the fourth generation off Solaris' own sheets"),
 'tm':('skoda_36tr', ''),
 'se4':('setra400', ''),
 'se5':('setra500', ''),
 'gt':('setra_cc400', "the S 416's posts, in the rhythm of the S 415"),
 'gt5':('setra_cc500', ''),
 'dt':('setra_dt setra_dt4', 'the tail of the S 431 DT'),
 'man3':('man_12c', ''),
 'man2':('man_a21', ''),
 'mil':('man_ile', 'the doors of the 13 and 14 m ones'),
 'lr':('', "off the line drawings in MAN's brochure of 2015"),
 'lc':('', "off the line drawings in MAN's brochure of 2015"),
 'cio':('conecto conecto_lf1', 'the tail of the Conecto LF of 2007'),
 'c2':('citaro_c2', ''),
 'mb':('intouro2 intouro2_tail intouro3 integro', "the tails of the Intouro since 2020 (the Tourismo's) and of the Integro"),
 'to':('tourismo2 tourismo3', 'the tail of the Tourismo of 2006-2017'),
 'sc':('citywide citywide2', 'the doors of the 12,6 and 13,7 m ones'),
 'il':('interlink', 'the tail; the 14,7 m car is the 12,2 m one made longer'),
 'ev':('evadys evadys_tail evadys25 magelys', ''),
 'arw':('arway', 'the off side'),
 'axer':('axer recreo', 'the 12,8 m Axer: .765 m longer before the rear axle'),
 'iz':('irizar_i4 irizar_i4b irizar_i6s', 'the axles of the 15,4 m i6S'),
 'iz8':('irizar_i8 irizar_pb', "the tail of the i8 (the PB's)"),
 'tl':('tourliner', "the Jetliner C: no photograph, the Tourliner's face on a lower body; the Tourliner's tail is that of the series before"),
 'fut':('futura', 'the tail, after the side elevation'),
 'bl':('beulas', 'length and axles'),
 'vec':('vectio', ''),
 'novo':('novociti', 'cars of the facelift wear the older face'),
 'cbus':('', "off the drawings in Isuzu's catalogue and two photographs"),
 'neoc':('bmc alpino', "the tail of the Neocity (the Procity's); the MidCity is the Sprinter"),
 'md9':('md9', ''),
 'ros':('rosero', ''),
 'cyt':('cytios', ''),
 'dek':('dekstra dekstra_lf', ''),
 'spr':('sprinter sprinter907 daily_van', 'the lengths of the KHMC conversions; the Feniksbus'),
 'vw':('expert', ''),
 'v79':('volvo7900', ''),
 'eko':('ekova', 'the tail'),
 'urb':('urbis', 'the tail and the door side; the axles'),
 'boz':('bozankaya', 'the tail and the doors'),
 'tr21':('t21', "Ostrava's own cars"),
}
def table():
    from families import FAMILIES as F; import reg_data,reg_hand,bus_data as D
    A={**reg_data.REG_USE,**reg_hand.REG_HAND}; V=collections.defaultdict(lambda:collections.defaultdict(list))
    for k,f in F.items():
        if f.get("mode") not in("bus","trolleybus"): continue
        for l in f["liveries"]:
            if f["script"]=="regio.py": q=A[f"{k}/{l}"][0]; V[q[0]][(q[1],len(q[3]),"CNG" if q[6] else "","high floor" if q[7] else "")].append(f"{k}/{l}")
            elif f["script"]=="buses.py": u=D.USE.get(f"{k}/{l}") or D.EXTRA.get(k); u and V[u[0]][(D.VAR[u[1][0]]["B"],len(D.VAR[u[1][0]]["DR"]),u[1][0],"")].append(f"{k}/{l}")
            else: V["ns"][(k.split("/")[1],"","","")].append(f"{k}/{l}")
    return V
if __name__=="__main__":
    V=table(); D=lambda q:ast.get_docstring(ast.parse(open(f"{H}/{q}.py",encoding="utf-8").read())) or ""; o=["# Buses and trolleybuses: what every body was measured on","","Written by `tools/blendrender/measure/buslist.py`. Every body stands on the maker's drawing or on photographs of Wikimedia Commons, solved for with `solve.py`; the heads of the scripts name them. The last column is what was looked for and not found, or is assumed.","","| Body | Variants | Liveries | Scripts in `measure/` | Not seen or assumed |","| --- | --- | --- | --- | --- |"]; S=[]
    for t,fs in BODIES:
        n=[x for f in fs.split() for x in V[f]]; q,w=STATE[fs.split()[0]]; S+=[x for x in q.split() if x not in S]; o.append(f"| {t} | {len(n)} | {sum(len(V[f][x]) for f in fs.split() for x in V[f])} | {', '.join(f'`{x}.py`' for x in q.split())} | {w} |")
    o+=["","## Sources",""]+[f"- `{q}.py`: {' '.join(D(q).split())}" for q in S]
    open(H+"/BUSES.md","w",encoding="utf-8").write("\n".join(o)+"\n"); print(len(BODIES),"bodies",sum(len(V[f]) for f in V),"variants,",sum(len(x) for f in V for x in V[f].values()),"liveries; not in the list:",set(V)-{f for _,fs in BODIES for f in fs.split()})

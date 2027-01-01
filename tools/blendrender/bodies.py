# Bodies measured on photographs (measure/*.py; the working list is measure/BUSES.md). Metres from the foremost point of the nose; keys are (face, length in reg_data / reg_hand, how many doors, "gas" or "", "high" or "").
# B = length as measured, AX axles, DR doors (from, to, leaves), R / L = the panes that light up, SR / SL = the panes with sliding windows, bz = the lower edge of the glazing along the bus, drv = the sash of the driver's window (from, to, z, z),
# grille = the engine's grille on the right (from, to, z, z), vent = the one on the left, pid = where Prague's red columns stand on the left and on the right side, AC = roof unit
BODIES={
 # Crossway LE LINE 12M: measure/crossway_le_line.py
 ("cw",12.0,2,"",""):dict(B=12.34,AX=(2.80,9.00),DR=((.50,1.42,1),(6.02,7.39,2)),L=((.42,1.98),(2.07,3.57),(3.65,5.11),(5.19,6.66),(6.74,8.21),(8.29,9.78),(9.86,11.36)),R=((1.50,1.98),(2.07,3.57),(3.65,5.11),(5.19,5.94),(7.47,8.21),(8.29,9.78),(9.86,11.36)),
   SL=((3.65,5.11),(5.19,6.66),(6.74,8.21),(8.29,9.78),(9.86,11.36)),SR=((3.65,5.11),(9.86,11.36)),bz=([.30,.44,.59,.79,1.13,1.60,7.47,7.76,8.05,8.24,8.62,8.98,9.33],[1.03,1.06,1.11,1.14,1.17,1.195,1.195,1.23,1.30,1.36,1.42,1.45,1.465]),drv=(.90,1.34,1.64,2.28),grille=(11.02,12.05,.45,1.28),vent=(11.62,11.98,1.22,1.40),AC=(3.90,6.45,.86,.19)),
 # Crossway LE LINE 10,8M: measure/crossway_le_line_108.py
 ("cw",10.8,2,"",""):dict(B=11.03,AX=(2.80,7.71),DR=((.50,1.37,1),(4.71,6.08,2)),L=((.42,1.90),(1.98,3.48),(3.56,5.36),(5.44,6.94),(7.02,8.49),(8.57,10.03)),R=((1.45,1.97),(2.05,3.53),(3.61,4.63),(6.16,6.94),(7.02,8.49),(8.57,10.03)),
   SL=((3.56,5.36),(7.02,8.49)),SR=((3.61,4.63),(8.57,10.03)),bz=([.30,.36,.79,1.15,1.51,1.94],[1.02,1.05,1.20,1.32,1.42,1.47]),drv=(.86,1.52,1.60,2.53),grille=(9.70,10.72,.45,1.25),vent=(10.27,10.66,1.22,1.40),AC=(4.08,6.45,.86,.18)),
 # Crossway LE CITY 12M with three doors: measure/crossway_le_city_12.py; the door side steps down between the rear axle and the second door, the off side is straight
 ("cw",12.0,3,"",""):dict(B=12.34,AX=(2.80,9.00),DR=((.56,1.94,2),(5.92,7.44,2),(9.98,10.95,2)),L=((.42,1.94),(2.02,3.52),(3.60,5.11),(5.19,6.69),(6.77,8.26),(8.34,9.81),(9.89,11.36)),R=((2.06,3.54),(3.62,5.10),(5.18,5.86),(7.50,8.32),(8.40,9.82),(11.01,11.40)),
   SL=((3.60,5.11),(6.77,8.26),(9.89,11.36)),SR=((3.62,5.10),(8.40,9.82)),bz=([.30,.53,.80,1.13,1.44,1.74],[1.02,1.13,1.22,1.33,1.42,1.474]),bzR=([0,7.39,8.25],[1.21,1.21,1.465]),drv=(.90,1.34,1.64,2.28),grille=(11.02,12.05,.45,1.26),vent=(11.61,11.95,1.22,1.41),AC=(3.00,6.30,.86,.18)),
}
NP=dict(AC=(1.71,6.38,.98,.25),EXTRA=((5.74,9.97,1.05,.05),(7.83,9.90,.90,.19)))                       # the gas roof, off "Orlová, autobus na z. Samoobsluha (1)"
BODIES["cw",12.0,3,"gas",""]={**BODIES["cw",12.0,3,"",""],**NP}

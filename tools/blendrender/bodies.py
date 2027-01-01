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
}

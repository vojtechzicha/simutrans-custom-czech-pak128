"""Every family with a 3D model, for sheet.py: its script, the metres of each sheet row (over the buffers or couplers, for a
section of a unit to the middle of the joint), its lamps (head, tail, both = white in front and red behind, or None) and per
livery the colour of the thin line that is kept in full colour (None = no line) or dict(thin=colour, rows=(rows it has)).
`script` is shared by every family with the same body; it reads FAMILY and LIVERY."""
YELLOW=(236,186,36); RED=(206,34,32)

FAMILIES={
    "ceske-drahy/847":dict(script="cd_847.py",metres=(22.2,22.2),lamps=("head","tail"),
                           liveries=dict(najbrt2=YELLOW,pidsedocervena=YELLOW,plzenskykraj=None,pardubickykraj=RED)),
    "ceske-drahy/844":dict(script="cd_844.py",metres=(21.865,21.865),lamps=("head","tail"),
                           liveries=dict(najbrt2=YELLOW,pardubickykraj=RED,plzenskykraj=None)),
}
def none(*names): return {n:None for n in names}
# Stadler Regio-Shuttle RS1, 25.5 m
for path,liv in {"ceske-drahy/840":none("najbrt1","libereckykraj"),
                 "ceske-drahy/841":none("najbrt1","velkemezirici","jaromerice","namest","chotebor","novemestonamorave","bystricenadpernstejnem","rodinnepasy","jihlava","vysocina","odeg"),
                 "ceske-drahy/841_2":dict(none("dukzelenobila","hzlkremovacervena","pidsedocervena","najbrt2","svetlesheda"),pardubickykraj=RED),
                 "ceske-drahy/841_3":none("pidsedocervena","libereckykraj"),
                 "gw-train-regio/841_2":none("plzenskykraj","ideska","oranzovozelena"),
                 "agilis/650":none("agilis"),
                 "die-landerbahn/650":none("vogtlandbahn","oberpfalzbahn","egronet","trilex")}.items():
    FAMILIES[path]=dict(script="rs1.py",metres=(25.5,),lamps=("both",),liveries=liv)

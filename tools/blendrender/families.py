"""Every family with a 3D model, for sheet.py: its script, the metres of each sheet row (over the buffers or couplers, for a
section of a unit to the middle of the joint), its lamps (head, tail, both = white in front and red behind, or None) and per
livery the colour of the thin line that is kept in full colour (None = no line) or dict(thin=colour, rows=(rows it has)).
`joints` is for a unit whose joints fall between whole lengths (GTW 17.30 + 4.06 + 17.30 m): one scale for the whole unit, each section
drawn at its true place, and kit.share() gives the sections their lengths; `unit` = rows of one unit if the sheet has several.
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
                 "ceske-drahy/841":none("najbrt1","velkemezirici","jaromerice","namest","chotebor","novemestonamorave","bystricenadpernstejnem","rodinnepasy","jihlava","vysocina","trebic","zdarnadsazavou","havlickuvbrod","odeg"),
                 "ceske-drahy/841_2":dict(none("dukzelenobila","hzlkremovacervena","pidsedocervena","najbrt2","svetlesheda"),pardubickykraj=RED),
                 "ceske-drahy/841_3":none("pidsedocervena","libereckykraj"),
                 "gw-train-regio/841_2":none("plzenskykraj","ideska","oranzovozelena"),
                 "agilis/650":none("agilis"),
                 "die-landerbahn/650":none("vogtlandbahn","oberpfalzbahn","egronet","trilex")}.items():
    FAMILIES[path]=dict(script="rs1.py",metres=(25.5,),lamps=("both",),liveries=liv)
# ČSD M 152.0: 810, 809, their trailers and the rebuilt 811 and 816, 13.97 m
CAR=lambda *n:{k:dict(rows=(0,)) for k in n}                       # liveries the trailer never had
for path,rows,liv in (("ceske-drahy/809",1,none("najbrt1","najbrt2","cervenokremova","cervenozluta","ods","polomaceny","oranzovakampan")),
                      ("ceske-drahy/810",2,{**none("najbrt1","najbrt2","cervenokremova","ods","polomaceny"),**CAR("pardubickykraj","pidcervenomodrobila","cervenozluta","znojmoretz","visnova","oranzovakampan")}),
                      ("ceske-drahy/811",2,none("najbrt2")),
                      ("gw-train-regio/810",2,{**none("oranzovozelena"),**CAR("zlutocerna","blonski")}),
                      ("kzc/809",1,none("najbrt1")),
                      ("kzc/810",2,{**none("polomaceny"),**CAR("polomacenysedy","polomacenyzlutypruh")}),
                      ("azd-praha/810",2,none("modrozluta")),
                      ("gepard-express/810",1,none("polomacenygepard")),
                      ("railway-capital/810",1,none("polomacenyrc")),
                      ("railway-capital/811",2,none("oranzova","blonski"))):
    FAMILIES[path]=dict(script="m152.py",metres=(13.97,)*rows,lamps=("both",)*rows,liveries=liv)
# RegioNova, rebuilt from the M 152.0: cab cars 14.22 m, the middle car of the Trio 13.97 m
NOVA=("zlutozelena","najbrt2","pidsedocervena")
FAMILIES["ceske-drahy/814_0"]=dict(script="m814.py",metres=(14.22,)*4,lamps=("head","tail","head","tail"),liveries=none(*NOVA,"plzenskykraj","pardubickykraj","vysocina","ropmoravskoslezsko","loutky","hereret"))
FAMILIES["ceske-drahy/814_2"]=dict(script="m814.py",metres=(14.22,13.97,14.22),lamps=("head",None,"tail"),liveries=none(*NOVA))
FAMILIES["gw-train-regio/814_5"]=dict(script="m814.py",metres=(14.22,)*4,lamps=("head","tail","head","tail"),liveries=none("oranzovozelena"))
# ČD 842, 843, 854 with their trailers and control cars
FAMILIES["ceske-drahy/842"]=dict(script="m84x.py",metres=(25.2,24.5,24.5,24.5,24.5,24.5),lamps=("both","both","tail","head","tail","head"),
                                 liveries=dict(najbrt1=dict(thin=YELLOW,rows=(0,4,5)),najbrt2=YELLOW,cervenokremova=YELLOW))
FAMILIES["ceske-drahy/843"]=dict(script="m84x.py",metres=(25.2,19.7,19.7,19.7),lamps=("both","both","tail","head"),liveries=none("najbrt1","najbrt2","cervenokremova"))
FAMILIES["ceske-drahy/854"]=dict(script="m84x.py",metres=(24.79,),lamps=("both",),liveries=none("cervenokremova","najbrt2","polomaceny"))
# Alstom Coradia LINT: 41.81 m in two halves, 27.26 m in one car
for path,liv in (("arriva/846",none("arrivamodra","bilooranzova")),("leo-express/846",none("bilooranzova")),("leo-express/648",none("modrostribrnazluta"))):
    FAMILIES[path]=dict(script="lint.py",metres=(20.905,20.905),lamps=("head","tail"),liveries=liv)
for path,liv in (("arriva/832",none("arrivamodra","bilooranzova")),("leo-express/832",none("bilooranzova"))):
    FAMILIES[path]=dict(script="lint.py",metres=(27.26,),lamps=("both",),liveries=liv)
# DB 628.2 + 928.2, 22.7 m a car
for path,rows,liv in (("arriva/845",2,none("arrivamodra","arrivamodrabezpruhu","tyrkysovokremova","dbcervena")),("gw-train-regio/845",3,none("oranzovozelena","dukzelenooranzova")),("regiojet/628_2",2,none("dukzelenozluta","regiojetzluta"))):
    FAMILIES[path]=dict(script="db628.py",metres=(22.7,)*rows,lamps=("head","tail","tail")[:rows],liveries=liv)
# Stadler GTW 2/6: cab car 17.30 m, power module 4.06 m
for path,liv in (("ceske-drahy/848",none("najbrt2","jeseniky","konicko")),("arriva/848",none("arrivamodra","jihomoravskykraj","plzenskykraj"))):
    FAMILIES[path]=dict(script="gtw.py",metres=(17.30,4.06,17.30),joints=True,lamps=("head",None,"tail"),liveries=liv)
# Siemens Desiro Classic, 41.7 m
for path,liv in (("arriva/642",none("arrivamodra","crystalvalley","dbcervena")),("ceske-drahy/642",none("dukzelenobila")),("db-regio/642",dict(dbcervena=YELLOW,vvo=YELLOW)),("die-landerbahn/642",none("trilex","trilexzelena"))):
    FAMILIES[path]=dict(script="desiro.py",metres=(20.85,20.85),lamps=("head","tail"),liveries=liv)
# Siemens-Duewag RegioSprinter, 24.8 m in three modules
for path,rows,liv in (("azd-praha/818",3,none("svestkovadraha")),("die-landerbahn-cz/654",3,none("vogtlandbahn")),("gw-train-regio/818",6,none("oranzovozelena"))):
    FAMILIES[path]=dict(script="regiosprinter.py",metres=(10.20,4.40,10.20)*(rows//3),joints=True,unit=3,lamps=("head",None,"tail")*(rows//3),liveries=liv)
# DB 612, 51.75 m
FAMILIES["db-regio/612"]=dict(script="db612.py",metres=(25.875,25.875),lamps=("head","tail"),liveries=dict(dbcervena=YELLOW))
# M 152.0 rebuilt by ŽOS Zvolen into two-car units with new faces, 28.82 m
for path,liv in (("zssk/813","cervenobilasiva"),("kzc/813_2","pidmodrobilacervena")):
    FAMILIES[path]=dict(script="m813.py",metres=(14.41,14.41),lamps=("head","tail"),liveries=none(liv))
# KŽC: M 262 "kredenc" (830, 831), 21.24 m, and M 286.1 (851), 24.79 m
FAMILIES["kzc/830"]=dict(script="m262.py",metres=(21.24,21.24),lamps=("both","both"),liveries=dict(polomaceny=None,cervenozluta=dict(rows=(0,))))
FAMILIES["kzc/851"]=dict(script="m84x.py",metres=(24.79,),lamps=("both",),liveries=none("polomaceny"))
# Tatra M 131.1 "Hurvínek", 12.10 m
FAMILIES["mbm-rail/m131_1"]=dict(script="m131.py",metres=(12.10,),lamps=("both",),liveries=none("vinova"))
# ---- electric and battery units
# Škoda RegioPanter, InterPanter, Moravia: every car 26.45 m
H2=("head","tail"); H3=("head",None,"tail")
for path,lamps,liv in (("ceske-drahy/440",H3,dict(najbrt1_2=YELLOW,najbrt2=YELLOW)),("ceske-drahy/640",H3,dict(najbrt1_2=YELLOW,najbrt2=YELLOW)),
                       ("ceske-drahy/640_1",H3,dict(najbrt1_2=YELLOW,najbrt2=YELLOW,pardubickykraj=RED)),("ceske-drahy/640_2",H3,dict(najbrt2=YELLOW,pidsedocervena=None)),
                       ("ceske-drahy/650",H2,dict(najbrt1_2=YELLOW,najbrt2=YELLOW)),("ceske-drahy/650_2",H2,dict(najbrt2=YELLOW,plzenskykraj=None,odis=None)),("arriva/650",H2,none("plzenskykraj")),
                       ("ceske-drahy/690_0",H2,dict(cdzelenomodrobila=YELLOW)),("ceske-drahy/690_2",H2,dict(cdzelenomodrobila=YELLOW)),
                       ("ceske-drahy/530",("head",None,None,"tail"),none("jihomoravskykraj")),("ceske-drahy/550",H2,none("jihomoravskykraj")),
                       ("regiojet/640_2",H3,none("dukzelenozluta")),("regiojet/650_2",H2,none("dukzelenozluta")),
                       ("ceske-drahy/660_0",H3,dict(najbrt2=YELLOW)),("ceske-drahy/660_1",("head",None,None,None,"tail"),dict(najbrt2=YELLOW))):
    FAMILIES[path]=dict(script="panter.py",metres=(26.45,)*len(lamps),lamps=lamps,liveries=liv)
# ČD CityElefant, 26.4 m a car
FAMILIES["ceske-drahy/471"]=dict(script="cityelefant.py",metres=(26.4,)*3,lamps=H3,liveries=dict(cityelefantcervena=None,pidsedocervena=YELLOW,najbrt1=YELLOW,najbrt2=YELLOW,ledovec=YELLOW,pid20let=YELLOW,pid25let=None,odis=None,ropmoravskoslezsko=None))
# ČD 680 Pendolino: cab cars 27.65 m, the others 25.9 m
FAMILIES["ceske-drahy/680"]=dict(script="pendolino.py",metres=(27.65,)+(25.9,)*5+(27.65,),lamps=("head",None,None,None,None,None,"tail"),liveries=dict(cdpendolino=YELLOW))
# Leo Express 480, Stadler FLIRT: cab cars 21.09 m, the others 16.0 m from joint to joint
FAMILIES["leo-express/480"]=dict(script="flirt.py",metres=(21.09,16.0,16.0,16.0,21.09),lamps=("head",None,None,None,"tail"),liveries=none("cernozlata","cerna","cernooranzova"))
# ÖBB 4746 Cityjet, Siemens Desiro ML
FAMILIES["obb/4746"]=dict(script="desiroml.py",metres=(24.67,25.80,24.67),lamps=H3,liveries=none("cityjet"))
# Pesa Elf.eu, InterRegio200 and Elf 2 (the last with Jakobs bogies: 22 m end sections = 11, 16.5 m middle ones = 8)
for path,metres,liv in (("regiojet/654",(25.85,25.85),none("dukzelenozluta")),("regiojet/655",(25.8,23.9,25.8),none("pidsedocervena")),("regiojet/666",(26.5,26.0,26.0,26.5),none("zluta")),("regiojet/667",(26.5,26.0,26.5),none("zluta")),
                        ("koleje-slaskie/21wea",(22.0,16.5,22.0),none("bilomodra","niebonadbeskidami")),("koleje-slaskie/22wed",(22.0,16.45,16.45,22.0),none("bilomodra"))):
    FAMILIES[path]=dict(script="pesa.py",metres=metres,lamps=("head",)+(None,)*(len(metres)-2)+("tail",),liveries=liv)
# Newag Impuls (Jakobs bogies: 21.5-21.65 m end sections = 11, 15.9-16.3 m middle ones = 8)
for path,metres,liv in (("koleje-dolnoslaskie/45we",(21.5,15.95,15.9,15.9,21.55),none("bilozluta")),("koleje-dolnoslaskie/31we",(21.5,15.95,15.9,21.55),none("bilozluta")),("koleje-slaskie/31webc",(21.65,16.3,16.3,21.65),none("bilomodra"))):
    FAMILIES[path]=dict(script="impuls.py",metres=metres,lamps=("head",)+(None,)*(len(metres)-2)+("tail",),liveries=liv)
FAMILIES["regiojet/665"]=dict(script="sirius.py",metres=(22.0,16.8,16.8,16.8,16.8,22.0),lamps=("head",None,None,None,None,"tail"),liveries=none("antracitovozluta","seda"))
# Prague metro: a set of five cars is 96.4-96.7 m = 64 units long, exactly four tiles; its joints fall between whole lengths
FAMILIES["dpp/81_71m"]=dict(script="metro.py",metres=(19.398,19.21,19.21,19.21,19.398),joints=True,lamps=("head",None,None,None,"tail"),liveries=none("sedocervena","bilocervena"))
FAMILIES["dpp/m1"]=dict(script="metro.py",metres=(19.521,19.206,19.206,19.206,19.521),joints=True,lamps=("head",None,None,None,"tail"),liveries=none("stribrnocervena","vodafone","emirates","komercnibanka"))
# ---- locomotives
V=("both",)
for path,liv in (("ceske-drahy/193",none("vectron","vectronrsl","rslbila","vuz","vanoce")),("ceske-drahy/384",none("cd384")),("leo-express/193",none("bilooranzova","railpool")),("regiojet/193",none("zluta")),("zssk/193",none("pohyb")),
                 ("pkp-intercity/vectron",none("balticexpress","kierunekeuropa","gmpbila","cargounitkrajina","adriaticexpress"))): FAMILIES[path]=dict(script="vectron.py",metres=(18.98,),lamps=V,liveries=liv)
for path,liv in (("ceske-drahy/162",none("najbrt2","najbrt1_2","zelenokremova")),("ceske-drahy/163",none("najbrt2","zelenozluta","najbrt1_2")),("ceske-drahy/362",none("najbrt2","najbrt1_2","modrokremova","es4991","modrozluta","runczech")),
                 ("ceske-drahy/371",none("najbrt2","najbrt1_2","cervenozluta")),("regiojet/162",none("zluta")),("zssk/361_1",none("cervenobila","korporatni")),("zsr/362",none("modrobezova"))): FAMILIES[path]=dict(script="eso.py",metres=(16.8,),lamps=V,liveries=liv)
FAMILIES["regiojet/362_2"]=dict(script="eso.py",metres=(16.8,)*6,lamps=V*6,liveries={l:dict(rows=(r,)) for r,l in enumerate(("csdmodrozluta","fnmzelenosediva","zluta","zlutosediva","modrobila","zelenozluta"))})       # one locomotive a row
FAMILIES["ceske-drahy/151"]=dict(script="e4992.py",metres=(16.74,),lamps=V,liveries=none("najbrt1_2","najbrt2","csdzelenokremova","fakulta"))
FAMILIES["ceske-drahy/242"]=dict(script="plechac.py",metres=(16.44,),lamps=V,liveries=none("cervenokremova","najbrt2","najbrt1_2"))
for path,liv in (("ceske-drahy/111",none("najbrt2","najbrt1_2","csdzelenokremova")),("ceske-drahy/113",none("oranzovokremova","zelenokremova","csdzelenokremova")),("ceske-drahy/210",none("najbrt2","modrokremova","cervenozluta"))): FAMILIES[path]=dict(script="zehlicka.py",metres=(14.4,),lamps=V,liveries=liv)
FAMILIES["ceske-drahy/380"]=dict(script="e109.py",metres=(18.0,),lamps=V,liveries=none("cd109e","najbrt2"))
FAMILIES["ceske-drahy/1216"]=dict(script="taurus.py",metres=(19.58,)*2,lamps=V*2,liveries=dict(najbrt2=dict(rows=(0,)),railjet={}))
FAMILIES["obb/1216"]=dict(script="taurus.py",metres=(19.58,)*2,lamps=V*2,liveries=dict(railjet={},obbcervena=dict(rows=(0,))))
FAMILIES["obb/1116"]=dict(script="taurus.py",metres=(19.28,),lamps=V,liveries=none("obbcervena","cityjet"))
FAMILIES["pkp-intercity/eu44"]=dict(script="taurus.py",metres=(19.58,),lamps=V,liveries=none("intercity","intercitypruh"))
FAMILIES["regiojet/386_2"]=dict(script="traxx.py",metres=(18.9,),lamps=V,liveries=none("zluta"))
FAMILIES["regiojet/388_2"]=dict(script="traxx.py",metres=(18.9,)*2,lamps=V*2,liveries=dict(zluta=dict(rows=(0,)),zlutapool={}))
FAMILIES["european-sleeper/186"]=dict(script="traxx.py",metres=(18.9,),lamps=V,liveries=none("lineas","railpool"))
FAMILIES["pkp-intercity/ep09"]=dict(script="ep09.py",metres=(16.74,),lamps=V,liveries=none("intercity","rodzyn"))
FAMILIES["pkp-intercity/eu07"]=dict(script="eu07.py",metres=(15.915,),lamps=V,liveries=none("intercity"))
FAMILIES["die-landerbahn/223"]=dict(script="er20.py",metres=(19.28,),lamps=V,liveries=none("alex"))
for path,liv in (("ceske-drahy/754",none("najbrt2","najbrt1_2","najbrt1","cervenozluta","modrokremova","zelenobila","modrobilablesk","celocervena","cervenobilablesk","cernobilablesk","zelenobilablesk","cervenobila")),
                 ("ceske-drahy/750",none("zelenosediva","najbrt1_2")),("ceske-drahy/750_7",none("najbrt2","najbrt1_2"))): FAMILIES[path]=dict(script="brejlovec.py",metres=(16.54,),lamps=V,liveries=liv)
FAMILIES["kzc/749"]=dict(script="bardotka.py",metres=(16.5,),lamps=V,liveries=none("vinovosediva","cervenosediva","modrobila"))
FAMILIES["kzc/751"]=dict(script="bardotka.py",metres=(16.5,),lamps=V,liveries=none("cervenozluta"))
for path,metres,liv in (("ceske-drahy/714",14.24,none("cervenomodra","najbrt2","najbrt1_2","cyklohracek")),("ceske-drahy/743_2",14.22,none("najbrt2")),("ceske-drahy/704",7.5,none("cervenokremova","najbrt2","najbrt1_2")),("ceske-drahy/794",7.94,none("najbrt2")),("ceske-drahy/799",7.24,none("oranzovomodra","najbrt2")),
                        ("regiojet/703",7.22,none("cervenobila")),("regiojet/730",13.98,none("fialovozluta")),("regiojet/740",13.6,none("bilozelena")),("mbm-rail/708",9.45,none("oranzovomodra"))): FAMILIES[path]=dict(script="hoods.py",metres=(metres,),lamps=V,liveries=liv)
# ---- coaches: the types and their lengths are in coach_data.py
import coach_data as _C
def _coach(path,thin=None,**liv):
    """liv: name = None (every row) or the rows that wear it"""
    L=[_C.CD[i.partition("-")[0]]["L"] if path.startswith("ceske") else 26.4 for i in _C.ROWS[path]] if path in _C.ROWS else [T["L"] for _,T in sorted(_C.COACH[path].items())]
    FAMILIES[path]=dict(script="coach.py",metres=tuple(L),lamps=(None,)*len(L),liveries={k:dict(**({"rows":v} if v else {}),**({"thin":thin} if thin else {})) for k,v in liv.items()})
_coach("ceske-drahy/coach_uicz",YELLOW,najbrt2=None,najbrt1=(3,)); _coach("ceske-drahy/coach_uicy",YELLOW,najbrt2=None); _coach("ceske-drahy/coach_bautzen",YELLOW,najbrt2=None,najbrtwrbila=(3,))
_coach("ceske-drahy/coach_honecker",najbrt2=None,najbrt1=(0,1,3),zelenobila=(0,1)); _coach("ceske-drahy/coach_obb",YELLOW,najbrt2=None,obb=(1,)); _coach("ceske-drahy/coach_y70",YELLOW,najbrt2=None,najbrtbd2=(5,),najbrtbd1=(5,))
for _p in ("astra","sbb","uicx"): _coach("regiojet/"+_p,zluta=None)
_coach("regiojet/db",zluta=None,dbic=(5,7))
_coach("regiojet/obb",zluta=None,zlutacervenastrecha=(0,3))
_coach("obb/ic",obbsedocervena=None); _coach("obb/nightjet",nightjet=None,nightjet2=(0,)); _coach("die-landerbahn/alexvozy",alex=None); _coach("european-sleeper/vozy",vinovokremova=(0,2,3),euroexpressmesic=(0,1),rdcmodra=(0,4),nerezova=(5,))
_coach("mav/ic",mavic=None); _coach("mav/nocni",mavic=None); _coach("pkp-intercity/vozy",intercity=None); _coach("pkp-intercity/nocni",modrobila=None)
_coach("zssk/vozy_z",YELLOW,cervenobilasiva=None); _coach("zssk/vozy_y",YELLOW,cervenobilasiva=None); _coach("zssk/wlabmee",cervenobilasiva=None)
_coach("leo-express/ic",sedooranzova=None); _coach("leo-express/bvcmz",rdcmodra=None); _coach("kzc/y_vozy",YELLOW,csdzelena=None)
# ---- Siemens Viaggio Comfort sets, 26.4 m: cab cars at the tail of one half of the sheet, leading in the other
_V=lambda rows,cabs:dict(script="viaggio.py",metres=(26.4,)*rows,lamps=tuple(cabs.get(i) for i in range(rows)))
FAMILIES["ceske-drahy/railjet"]=dict(_V(14,{6:"tail",7:"head"}),liveries=dict(railjet=YELLOW)); FAMILIES["ceske-drahy/interjet"]=dict(_V(10,{}),liveries=dict(interjet=YELLOW))
FAMILIES["ceske-drahy/comfortjet"]=dict(_V(7,{5:"tail",6:"head"}),liveries=dict(comfortjet=YELLOW)); FAMILIES["obb/railjet"]=dict(_V(10,{4:"tail",9:"head"}),liveries=none("railjet"))
FAMILIES["obb/cityshuttle"]=dict(script="cityshuttle.py",metres=(26.4,26.4),lamps=("head",None),liveries=none("cityshuttle"))
# ---- double-deckers
FAMILIES["ceske-drahy/coach_patrove"]=dict(script="patrove.py",metres=(26.8,26.8),lamps=(None,None),liveries=none("najbrt2"))
FAMILIES["ceske-drahy/13ev"]=dict(script="patrove.py",metres=(26.8,)*4,lamps=("head","tail",None,None),liveries=dict(najbrt2=YELLOW))
FAMILIES["obb/dosto"]=dict(script="patrove.py",metres=(27.1,26.8),lamps=("head",None),liveries=none("cityshuttle","cityjet"))
_coach("ceske-drahy/coach_studenka",YELLOW,najbrt2=None,najbrt1=(3,4,5,6,7,8)); FAMILIES["ceske-drahy/coach_studenka"]["lamps"]=(None,)*5+("head","tail","head","tail")
FAMILIES["leo-express/talgo6"]=dict(script="talgo.py",metres=(12.2,13.1,13.1,13.1,13.1,12.4),lamps=("head",None,None,None,None,"tail"),liveries=none("bilooranzova"))
# ---- trailers of the old railcars
FAMILIES["kzc/bix"]=dict(script="privesy.py",metres=(18.5,18.5),lamps=(None,None),liveries=none("polomaceny")); FAMILIES["kzc/bmx"]=dict(script="privesy.py",metres=(24.72,),lamps=(None,),liveries=none("polomaceny")); FAMILIES["mbm-rail/blm"]=dict(script="privesy.py",metres=(12.2,),lamps=(None,),liveries=none("tmavocervena"))
# ======== trams (mode tram): one scale with the trains; `joints` of the articulated ones draws every section at its true place
def _tram(path,script,metres,lamps,liveries,joints=False): FAMILIES[path]=dict(mode="tram",script=script,metres=tuple(metres),lamps=tuple(lamps),liveries=liveries,**({"joints":True} if joints else {}))
for _p,_l in (("dpo/t3",("dpomodrozluta",)),("dpo/t3sucs",("dpomodrozluta",)),("dpmo/tatra_t3rp",("dpmobilomodrocervena",)),("dplj/t3r_pv",("dpmljzelenobila",)),("dplj/t3m_04",("dpmljzelenobila",)),("dp-most-litvinov/t3m3",("mostzlutocervena",))): _tram(_p,"t3.py",(14.65,),("both",),none(*_l))
for _p,_l in (("dplj/t3r_plf",("dpmljzelenobila",)),("dplj/t3r_slf",("dpmljzelenobila",))): _tram(_p,"t3.py",(16.1,),("both",),none(*_l))
for _p,_m,_l in (("dpmb/t3r",14.65,("dpmbsedobilocervena",)),("dpmb/t3r_ev",14.65,("dpmbsedobilocervena",)),("dpmb/t3r_pv",14.65,("dpmbsedobilocervena",)),("dpmb/t3g",14.65,("dpmbsedobilocervena",)),("dpmb/t3p",14.65,("dpmbsedobilocervena",)),("dpp/t3m2_dvc",14.65,("dppcervenokremova",)),
                 ("dpp/t3r_p",14.65,("dppcervenokremova","dppvinovostribrna")),("dpp/t3r_pv",14.65,("dppcervenokremova","dppvinovostribrna")),("dpp/t3r_plf",16.1,("dppcervenokremova","dppvinovostribrna")),("pmdp/t3r_plf",16.1,("pmdpzlutosedobila",))): _tram(_p,"t3.py",(_m,),("both",),none(*_l))
_A="dpomodrozluta","dpotyrkysova"; _O="dpmobilomodrocervena"; _M="mostzlutocervena"; _P="pmdpzlutosedobila"
for _p,_m,_l in (("dpo/variolf",(16.1,),_A),("dpo/variolf2",(11.8,11.8),_A),("dpo/variolf2_plus",(11.8,11.8),("stribrna",)),("dpo/variolf3",(11.8,7.5,11.8),_A),("dpo/variolf3_s2",(11.8,7.5,11.8),_A),("dpmo/variolf",(16.1,),(_O,)),("dpmo/variolf_plus_o",(16.1,16.1),(_O,)),("dpmo/evo1",(16.1,),(_O,)),("dpmo/evo1_o",(16.1,16.1),(_O,)),
                 ("dp-most-litvinov/vario_lf_plus",(16.1,),(_M,)),("dp-most-litvinov/vario_lfr_s",(16.1,),(_M,)),("dp-most-litvinov/evo1",(16.1,),(_M,)),("dp-most-litvinov/evo2",(12.7,9.95),(_M,)),("dpmb/vario_lfr_e",(16.1,),("dpmbsedobilocervena",)),("dpmb/vario_lf2r_e",(11.8,11.8),("dpmbsedobilocervena",)),("dpmb/evo2",(12.7,9.95),("dpmbbilocervena",)),
                 ("pmdp/vario_lfr_s",(16.1,),(_P,)),("pmdp/variolf2_2in",(11.8,11.8),(_P,)),("pmdp/evo2",(12.7,9.95),(_P,))):
    _s=len(_m)==1 or _p.endswith("_o"); _tram(_p,"evo.py" if "evo" in _p or "2_2in" in _p else "vario.py",_m,("both",)*len(_m),none(*_l),not _s)
for _p,_m in (("dpp/t1",13.95),("dpp/t2",14.65),("dpp/t2r",14.65)): _tram(_p,"t1.py",(_m,),("both",),none("historicka"))
_K=(11.87,7.5,11.87)
for _p,_l in (("dpo/kt8d5r_n1",_A),("dpmb/kt8d5n",("dpmbsedobilocervena",)),("dpmb/kt8d5r_n2",("dpmbsedobilocervena",)),("dpp/kt8d5_rn2p",("pidsedocervena","dppcervenobiloseda")),("pmdp/kt8d5r_n2p",(_P,))): _tram(_p,"kt8.py",_K,("both",)*3,none(*_l),True)
for _p,_l in (("dpo/t6a5",("dpomodrozluta",)),("dpmb/t6a5",("dpmbsedobilocervena",))): _tram(_p,"kt8.py",(15.4,15.4),("both",)*2,none(*_l))
_tram("dpmb/k3r_n","t3.py",(10.55,8.25,10.55),("both",)*3,none("dpmbsedobilocervena"),True)
_T=(6.52,7.65,6.52)
for _p,_l in (("dpo/ltm1008_astra",("dpomodrozluta",)),("dpo/t2001_trio",("dpomodrozluta",)),("dpmo/inekon_01_trio",(_O,)),("dpmb/03t_anitra",("dpmbbilocervena",)),("pmdp/03t_astra",("pmdpzlutoseda",))): _tram(_p,"astra.py",(6.615,7.5,6.615) if "trio" in _p else (6.85,7.5,6.34),("both",)*3,none(*_l),True)
_tram("pmdp/05t_vektra","astra.py",(6.85,7.5,4.33,7.5,6.35),("both",)*5,none("skodabilomodra"),True)
for _p,_m,_l in (("dpmb/13t",(6.5,6.8,4.25,6.8,6.5),("dpmbbilocervena",)),("dpp/14t",(6.5,6.8,4.25,6.8,6.5),("pidsedocervena","dppstribrnocervenocerna")),("dpp/15t",(11.25,9.5,11.25),("dppstribrnocervena",)),("dpp/15t4",(11.25,9.5,11.25),("dppbilocervena",)),
                    ("dpp/52t",(10.45,3.9,3.89,3.9,10.45),("pidsedocervena",)),("dpmb/45t",(11.05,9.5,11.05),("dpmbbilocervena",)),("pmdp/40t",(9.6,10.54,9.6),(_P,)),("dpo/39t_forcitysmart",(12.7,14.5),("dpotyrkysova",)),("dpo/tangonf2",(14.1,11.4),("dpotyrkysova",))):
    _tram(_p,"lowfloor.py",_m,("both",)*len(_m),none(*_l),True)
for _p,_m in (("dpp/ringhoffer",(9.6,)),("dpp/trabuko",(12.1,12.1)),("dpp/krizik_1891",(7.4,5.8,7.4,5.8)),("dpp/konka",(2.6,2.6,4.9,6.3,6.3,6.6,6.6,6.3,6.3)),("dpmb/konka",(2.6,2.6,4.9,6.5))): _tram(_p,"historic.py",_m,("both",)*len(_m),none("historicka"))
# ---------------------------------------------------------------- the Petřín funicular
for _p,_m,_l in (("dpp/lanovka_1985",12.1,"kremovozelena"),("dpp/lanovka_2026",12.3,"bilocerna")): FAMILIES[_p]=dict(script="funicular.py",metres=(_m,),lamps=("both",),liveries=none(_l))
# ======== buses and trolleybuses (modes bus, trolleybus): the same scale, drawn in the lane they drive in
def _bus(path,script,metres,lamps,liveries,joints=False,mode="bus"): FAMILIES[path]=dict(mode=mode,script=script,metres=tuple(metres),lamps=tuple(lamps),liveries=liveries,**({"joints":True} if joints else {}))
_N12={"praha/sor_ns_12":("pidsedocervena","pidcervenomodrobila"),"dpp/ens_12":("pidsedocervena",),"dpmb/sor_ns_12":("dpmbbilocervena",),"mhd-trinec/sor_ns_12":("trinecbilozelena",),"dp-most-litvinov/sor_ns_12":("mostzlutocervena",),
      "dplj/sor_ns_12":("dpmljzelenobila",),"dplj/sor_nsg_12":("dpmljzelenobila",),"dpmhk/sor_ns_12":("dpmhkcervenozlutobila",),"dpmhk/sor_ns_12_electric":("dpmhkcervenozlutobila",),"dpmo/sor_ns_12_electric":("dpmobilomodrocervena",),
      "dpmul/sor_ns_12":("dpmulbilocervena",),"dszo/sor_ns_12":("dszozlutomodra",),"mdpo/sor_ns_12_electric":("mdpobilagrafika",),"mdpo/sor_nsg_12":("mdpobilocervena",),"mhd-frydek-mistek/sor_ns_12_electric":("zelenametaliza","frydekmistekpolep"),
      "mhd-frydek-mistek/sor_nsg_12":("frydekmistekpolep",),"mhd-havirov/sor_ns_12_electric":("zelenametaliza",),"mhd-havirov/sor_nsg_12":("havirovmodra",),"mhd-karvina/sor_ns_12":("karvinabilocerna",),"mhd-karvina/sor_ns_12_electric":("karvinabilocerna",),
      "mhd-kladno/sor_ns_12_electric":("kladnobilocervena",),"mhd-krnov/sor_ns_12":("krnovbila",),"mhd-trebic/sor_ns_12":("trebicbilocervena",),"mhd-trebic/sor_ns_12_electric":("trebicbilocervena",),"pmdp/sor_ns_12":("pmdpcervenocernobila",),
      "dpchj/sor_nsg_12":("dpchjbilomodra",),"dpkv/sor_nsg_12":("dpkvbilomodra",),"dpmj/sor_nsg_12":("jihlavakremovocervena",),"idsjmk/sor_nsg_12":("borszlutomodra",)}
_N18={"duk/sor_ns_18":("dukzelena",),"praha/sor_ns_18":("pidsedocervena",),"dpp/sor_ns_18":("dppcervenobila",),"dp-most-litvinov/sor_ns_18":("mostzlutocervena",),"dpmhk/sor_ns_18":("dpmhkcervenozlutobila",),"dpmul/sor_ns_18":("dpmulbilocervena",),"pmdp/sor_ns_18":("pmdpcervenocernobila",),
      "mhd-kladno/sor_ns_18_electric":("kladnobilocervena",),"dpchj/sor_nsg_18":("dpchjbilomodra",),"dplj/sor_nsg_18":("dpmljzelenobila",),"mhd-havirov/sor_nsg_18":("havirovmodra",)}
for _p,_l in _N12.items(): _bus(_p,"sor_ns.py",(12.0,),("both",),none(*_l))
for _p,_l in _N18.items(): _bus(_p,"sor_ns.py",(11.10,7.65),("head","tail"),none(*_l),True)
# the trolleybuses on the same body; poles = where they stand (row, metres from the front), the height of their foot, half their distance, their length
def _tb(path,script,metres,lamps,liveries,at,z=3.42,row=0,y=.28,n=6.2): _bus(path,script,metres,lamps,liveries,len(metres)>1,"trolleybus"); FAMILIES[path]["poles"]=dict(row=row,at=at,z=z,y=y,n=n)
_V="dpmhkcervenozlutobilasvisla"
for _p,_l in {"dpmb/32tr":"dpmbbilocervena","dpmhk/32tr":_V,"dpmj/32tr":"jihlavakremovocervena","dpmj/32tr_battery":"jihlavakremovocervena","dpmp/32tr":"dpmpbilocervena","dszo/32tr":"dszozlutomodra","mdpo/32tr":"mdpobilocervena","mdt/32tr":"mdtzlutomodra"}.items(): _tb(_p,"sor_ns.py",(12.0,),("both",),none(_l),5.3)
for _p,_l in {"dpmb/tns_12":"dpmbbilocervena","dpp/tns_12":"pidsedocervena","dpmj/tns_12_battery":"jihlavakremovocervena"}.items(): _tb(_p,"sor_ns.py",(12.0,),("both",),none(_l),6.2)
for _p,_l in {"dpmcb/33tr":"dpmcbcervena","dpmhk/33tr":_V,"dszo/33tr":"dszozlutomodra","mdt/33tr":"mdtzlutomodra","dpp/tns_18":"pidsedocervena"}.items(): _tb(_p,"sor_ns.py",(11.10,7.65),("head","tail"),none(_l),9.7)
# every other city body: buses.py with bus_data.py
from bus_data import USE as _USE,EXTRA as _EX,VAR as _VR, PAL as _PAL
from bodies import city as _ct
_VAR={k:_ct(k,v) for k,v in _VR.items()}                                   # with the measured lengths and joints
_POLECOL={"ochre":dict(col=(206,160,40)),"26tr":dict(col=(160,165,169),sleeve=(.86,(226,186,24))),"27tr":dict(col=(214,216,216),sleeve=(.45,(138,142,146))),"trollino":dict(col=(226,186,24)),"yellow":dict(col=(226,186,24)),"dpmb27":dict(col=(160,165,169)),"dpmp28":dict(col=(226,186,24))}      # POLECOL: the trolley poles of the Solaris, off photographs
def _city():
    from pathlib import Path
    R=Path(__file__).resolve().parents[2]; F={}
    for k,(t,v,_) in _USE.items(): F.setdefault(k.rsplit("/",1)[0],[v,[]])[1].append(k.rsplit("/",1)[1])
    for k,(t,v,_) in _EX.items():
        if k.count("/")==2: F.setdefault(k.rsplit("/",1)[0],[v,[]])[1].append(k.rsplit("/",1)[1])
        else: F[k]=[v,[x.stem for x in sorted((R/f"vehicle-{'trolleybus' if (R/'vehicle-trolleybus'/k).is_dir() else 'bus'}"/k/"sprites").glob("*.png")) if "@" not in x.name]]
    for k,(v,l) in F.items():
        mode="trolleybus" if (R/"vehicle-trolleybus"/k).is_dir() else "bus"; vs=v if len(set(v))>1 else v[:1]; M=[]; lm=[]; po=[]
        for n in vs:
            V=_VAR[n]; c=(0,*V["J"],V["B"]); a=len(M); M+=[round(q-p,3) for p,q in zip(c,c[1:])]; lm+=["both"] if len(c)==2 else ["head"]+["both"]*(len(c)-3)+["tail"]
            if "poles" in V: r=max(i for i,q in enumerate(c[:-1]) if q<=V["poles"]); po.append(dict(row=a+r,at=V["poles"]-c[r],z=V.get("pz",3.35),y=.28,n=6.2))
        _bus(k,"buses.py",M,lm,none(*l),any(_VAR[n]["J"] for n in vs),mode)
        pc=_PAL.get((_USE.get(f"{k}/{l[0]}") or (0,0,None))[2],{}).get("polecol") or next((c for n,c in (("dpo/26tr","26tr"),("dpo/27tr","27tr"),("dpo/solaristrollino","trollino"),("dpo/21tr","ochre")) if k.startswith(n)),None); [q.update(_POLECOL[pc]) for q in po if pc]
        if po: FAMILIES[k]["poles"]=po if len(po)>1 else po[0]
        if len(vs)>1 and _VAR[vs[0]]["J"]: FAMILIES[k]["unit"]=len(_VAR[vs[0]]["J"])+1
_city()
from reg_data import REG_USE as _RA
from reg_hand import REG_HAND as _RB
from bodies import MEASURED as _ME
_RU={**_RA,**_RB}
def _regional():
    """the regional buses of reg_data.py: one vehicle a family"""
    from pathlib import Path
    R=Path(__file__).resolve().parents[2]; F={}
    for k,v in _RU.items(): F.setdefault(k.rsplit("/",1)[0],[v,[]])[1].append(k.rsplit("/",1)[1])
    for k,(v,l) in F.items(): _bus(k,"regio.py",[round(_me["B"],3) if q[0] in _ME and (_me:=_ME[q[0]](k,q[1],len(q[3]),q[6])) else q[1] for q in v],["both"]*len(v),none(*l),False,"trolleybus" if (R/"vehicle-trolleybus"/k).is_dir() else "bus")
_regional()

"""Ganze Partien nur über kern/api.py, 260 Wochen mit festen Startwerten als Likud, Yesh Atid, Shas, Hadash und eigene Gründung, dazu eine mit
3 Spielern. Der Bot beantwortet jede Frage und probiert jede Woche einige Aktionen (tests/spieler_bot.py). Dauert zusammen etwa eine Stunde,
einzeln mit python3 tests/test_spieler_verlauf.py likud. KT_WOCHEN kürzt."""
import sys, os, warnings, time, pickle
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spieler_bot as SB
WOCHEN = int(os.environ.get("KT_WOCHEN", 260))
GRUENDUNG = {"gruendung": {"name": "Neue Mitte", "typ": "Programm", "position": {"S": 10, "N": 20, "R": -50, "W": 20, "F": -20}, "ziele": ["Säkulares Zentrum", "Säkulare Peripherie"],
                           "chef": {"name": "Dana Regev", "milieu": "Säkulares Zentrum", "anteil": "pragmatisch", "heimat": "Haifa", "typ": "Karrierist", "alter": 45, "bekanntheit": 70}}}

def _spiel(spieler, sw, opt=None, saat=1, ohne=()):
    t = time.time(); stand = {"w": 0}
    def melden(p, w):
        s = p.s; assert w == stand["w"] + 1; stand["w"] = w
        assert sum(s.sitze.values()) == (120 if s.sitze else 0), s.sitze
        assert all(f["partei"] in s.menschen for f in s.fragen); assert {x["partei"]: x["nr"] for x in p.spieler} == s.menschen
        if w % 52 == 0: pickle.dumps(s.__dict__); print(s.datum, [x["partei"] for x in p.spieler], "+".join(s.regierung.get("koalition") or ()), round(time.time() - t), "s", flush=True)
    p, z = SB.laufen(spieler, WOCHEN, sw, opt, saat=saat, melden=melden, ohne=ohne)
    assert stand["w"] == WOCHEN; print({k: v for k, v in sorted(z.items()) if not k.startswith("nein")}); return p, z

def test_likud(): _spiel([{"partei": "Likud"}], 1)
def test_yesh_atid(): _spiel([{"partei": "Yesh Atid"}], 2)
def test_shas(): _spiel([{"partei": "Shas"}], 3, {"kommunal": "bezirk"})
def test_hadash(): _spiel([{"partei": "Hadash"}], 4)
def test_gruendung(): _spiel([GRUENDUNG], 5)
def test_drei_spieler(): _spiel([{"partei": "Likud"}, {"partei": "Awoda"}, {"partei": "Hatnua"}], 6, {"ereignisse": "locker"}, ohne=("buendnis_anbieten",))[0].spieler   # ohne Fusion untereinander, damit alle 3 bis zum Ende spielen

def test_zuschauer():
    """Ohne Spieler rechnet die Partie Zahl für Zahl wie der Kern allein, auch als zweites Spiel im selben Programm."""
    from kern import api, spiel
    n = min(WOCHEN, 60); erg = []
    for _ in range(2):
        p = api.Partie.neu(1, [])
        for _ in range(n): b = p.zug_beenden(); assert b["woche_gerechnet"] and b["am_zug"] is None and b["fragen"] == 0
        erg.append((list(p.s.chronik), dict(p.s.sitze), p.s.zufall.random())); assert p.fragen() == [] and p.ausfuehren("thema_setzen", gesetz=None)["grund"] == "zuschauer"
    api.frisch(); s = spiel.neues_spiel(1)
    for _ in range(n): spiel.woche(s)
    erg.append((list(s.chronik), dict(s.sitze), s.zufall.random())); assert erg[0] == erg[1] == erg[2]

def teardown_module():
    from kern import api, spieler
    api.frisch(); spieler.MENSCHEN.clear()

if __name__ == "__main__":
    for k in (sys.argv[1:] or [k[5:] for k in list(globals()) if k.startswith("test_")]): print("==", k, flush=True); globals()["test_" + k]()

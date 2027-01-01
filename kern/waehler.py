"""Wählermodell des Spielkerns, Stand der Eichung ar1 (Konzept v322, Wählermodell mit Wählergruppen).
Übernommen aus dem Rechentest (bind_eich3.py), ohne Optimierer. Liefert Stimmenanteile je Liste."""
import json, copy, os
import numpy as np
from .modell import *
from . import modell as _modell
_DATEN = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "daten")
def aendern(D, aend):
    D = copy.deepcopy(D)
    for path, val in aend.items():
        ks = path.split("/"); d = D
        for k in ks[:-1]: d = d.setdefault(k, {})
        d[ks[-1]] = val
    return D
E = json.load(open(os.path.join(_DATEN, "final_v2.json"), encoding="utf-8"))
ASC = True
EXTRA = json.load(open(os.path.join(_DATEN, "einstellungen_ar2.json"), encoding="utf-8"))
TAG = "spiel"
if "A" in EXTRA: E["A"].update(EXTRA.pop("A"))
setze_wbet(EXTRA.pop("wbet", {}))
P = {k: v for k, v in E["P"].items() if k not in ("asc", "fix_B")}; P.update(EXTRA)
# 352 (FBY, Folgeauftrag zu v46, Pascal 16. Dezember 2026). Gewicht der Bindung im Nutzen mal Faktor (S). 358 (Folgeauftrag zu v47, Pascal
# 17. Dezember 2026) Standard ist 2,67, die Daten in daten/ sind dafür geeicht. Andere Faktoren nur zum Messen mit KT_BIND_FAKTOR.
# Im Spiel steht das Gewicht auf 0,9 (Eichung daten/final_v2.json), nicht auf 1,5 (das ist nur der Rechentest in modell.STANDARD).
# Zu jedem Faktor gehören eigene Daten (Startbindung je Zelle und Versatz am Wahltag), Dateiname mit Zusatz _bf<Faktor>, siehe daten_datei
BIND_STANDARD = 2.67   # 358
BIND_FAKTOR = float(os.environ.get("KT_BIND_FAKTOR") or BIND_STANDARD)
P["delta"] = P["delta"] * BIND_FAKTOR
# 377 (Vorschlag, Folgeauftrag zu v53 Punkt 2 c, Messgröße KT_POS_FAKTOR, Wert S, nicht im Standard). Gewicht der Positionen im Nutzen mal
# Faktor, damit die Unterschiede innerhalb einer Gruppe dasselbe Verhältnis zu Bindung und Boni bekommen wie vor 358 (Bindung mal 2,67)
POS_FAKTOR = float(os.environ.get("KT_POS_FAKTOR") or 1.0)
P["beta"] = P["beta"] * POS_FAKTOR
def daten_datei(name):
    """352, 358. Bei einem Faktor der Bindung ungleich dem Standard die dafür geeichte Datei (name_bf<Faktor>.json), wenn es sie gibt.
    Die alten Daten zum Faktor 1 liegen als name_bf1.json."""
    if BIND_FAKTOR != BIND_STANDARD:
        b, e = os.path.splitext(name); alt = f"{b}_bf{BIND_FAKTOR:g}{e}"
        if os.path.exists(os.path.join(_DATEN, alt)): return alt
    return name
# Frage EA (DX b, Folgeauftrag zu v25, nur zur Messung). Das Doc (Kandidatenorientierung) gibt „Einer von uns“ +0,4, die Eichung
# (daten/final_v2.json) steht auf 0. KT_ZETA setzt den Wert für eine Messung, Standard bleibt der Wert der Eichung
if os.environ.get("KT_ZETA"): P["zeta"] = float(os.environ["KT_ZETA"])
# Entscheidung AD (Folgeauftrag zu v16). Der Ausgangswert wirkt nur in den Zielmilieus der Parteien einer Liste, nicht in allen Milieus
# gleich. Vorher saß ein Drittel der Wähler der Union bei Gruppen außerhalb ihrer Zielmilieus und ging mit dem Abklingen nach rechts.
# Schalter KT_AUS=asc_ziel
ASC_NUR_ZIEL = "asc_ziel" not in (os.environ.get("KT_AUS") or "").split(",")
NEU_BREIT = "neuheit_breit" in (os.environ.get("KT_AN") or "").split(",")   # Frage EI
BOX = float(EXTRA.pop("box", 1.0)); P.pop("box", None)
GEW_LAND = float(EXTRA.pop("gew_land", 4.0)); ASC_STRAFE = float(EXTRA.pop("asc_strafe", 1.0))
P.pop("gew_land", None); P.pop("asc_strafe", None)
AUSN = EXTRA.pop("ausnahme", {}) if "ausnahme" in EXTRA else {}
SDF = EXTRA.pop("sd_faktor", {}) if "sd_faktor" in EXTRA else {}
P.pop("ausnahme", None); P.pop("sd_faktor", None)
# 161 (Folgeauftrag zu v19, C 1, von Pascal entschieden, Anteil und Lage S). Die Ultraorthodoxen bekommen einen zweiten, kleinen
# nationalen Flügel am oberen Rand von Sicherheit und Nation, der dem Rat nicht folgt. Startanteil 5 % (S), er wächst mit der Stimmung
# zur Sicherheit über das Verschieben der Flügel. Vorbild, unter den Haredim stieg der Anteil für Religiösen Zionismus und Otzma von
# 2021 auf 2022 von 4 auf 7 % (IDI). Schalter KT_AUS=rat_fluegel
RAT_FLUEGEL_AN = "rat_fluegel" not in (os.environ.get("KT_AUS") or "").split(",")
if RAT_FLUEGEL_AN:
    E["A"]["fluegel/Ultraorthodoxe"] = [
        {"name": "Hauptströmung", "anteil": 0.95, "richtung": {"W": 0, "R": 1, "S": 0, "F": 0, "N": 0}, "teil": {"S": [0.0, 0.75], "N": [0.0, 0.75]}},
        {"name": "Nationaler Rand", "anteil": 0.05, "richtung": {"W": 0, "R": 1, "S": 1, "F": 0, "N": 1}, "teil": {"S": [0.75, 1.0], "N": [0.75, 1.0]}, "verwandt": "Nationalreligiöse"}]
# 173 (Entwurf, Frage CB im Bericht v23, von Pascal am 7. Dezember 2026 als Entwurf hinter Schalter verlangt, Standard aus). Je Milieu
# ein kleiner Flügel jenseits der Lagergrenze (daten/fluegel_gegen.json). Schalter KT_AUS=fluegel_gegen
FLUEGEL_GEGEN = "fluegel_gegen" not in (os.environ.get("KT_AUS") or "").split(",")   # seit 8. Dezember 2026 an (von Pascal entschieden)
if FLUEGEL_GEGEN:
    import copy as _cp
    for _m, _n in json.load(open(os.path.join(_DATEN, "fluegel_gegen.json"), encoding="utf-8")).items():
        if _m.startswith("_"): continue
        _alt = _cp.deepcopy(E["A"].get("fluegel/" + _m) or D0["fluegel"][_m])
        _aus = _n.get("aus")   # nennt der Entwurf einen Flügel, kommt der Anteil nur aus diesem, sonst aus allen im Verhältnis
        for _f in _alt:
            if _aus is None: _f["anteil"] = _f["anteil"] * (1.0 - _n["anteil"])
            elif _f["name"] == _aus: _f["anteil"] = _f["anteil"] - _n["anteil"]
        E["A"]["fluegel/" + _m] = _alt + [dict(_n)]
# 266 (Nachtrag 3 zum Folgeauftrag zu v32, FK, von Pascal entschieden, Anteil und Lagen S). Dritter Flügel der arabischen Bürger, die
# Islamisch-Konservativen. Anteil 30 % des Milieus. Quellen, IDI 2015 Muslime in Israel 3 % sehr religiös, 32 % religiös, 47 %
# traditionell, 17 % nicht religiös, Muslime etwa 83 % der arabischen Bürger (ohne Drusen eher mehr), also religiöse Muslime etwa 29 %
# der arabischen Bürger. Ra'am 2021 und 2022 rund 38 % der Stimmen arabischer Parteien, ein Teil davon Familien und Beduinen im Negev
# über die Klientel, nicht über die Lage. Der Anteil kommt aus der Hauptströmung (70 auf 40 %), nicht aus den Integrationsorientierten,
# denn diese sind an den arabischen Stimmen für jüdische Parteien geeicht (188), und religiöse Wähler stimmten bis 2019 mit der
# Hauptströmung für die gemeinsame Liste. Lage, Religion oberes Ende der Spanne (Teil 0,6 bis 1,0, also +10 bis +50, Richtung religiös),
# Freiheit und Ordnung Richtung Ordnung (konservative Sozialmoral), Sicherheit, Nation und Wirtschaft in der Mitte der Spanne
# (Ra'am Sicherheit −75, Nation −40, Wirtschaft −45 liegen dort). Bindung wie bei 173 der kleinste Wert der vorhandenen Flügel, die
# Ausgangswerte der Partner der Vereinten Liste eicht der Start wie immer auf ihren Wähleranteil 2015. Schalter KT_AUS=arab_konservativ
ARAB_KONS = "arab_konservativ" not in (os.environ.get("KT_AUS") or "").split(",")
ARAB_KONS_ANTEIL = float(os.environ.get("KT_ARAB_KONS", "0.30"))   # Messwert KT_ARAB_KONS
if ARAB_KONS:
    import copy as _cp3
    _alt = _cp3.deepcopy(E["A"].get("fluegel/Arabische Bürger") or D0["fluegel"]["Arabische Bürger"])
    _haupt = next((f for f in _alt if f["name"] != "Integrationsorientierte"), None)
    if _haupt is not None and _haupt["anteil"] > ARAB_KONS_ANTEIL:
        _haupt["anteil"] = _haupt["anteil"] - ARAB_KONS_ANTEIL
        # Die Hauptströmung behält bei Religion den übrigen Teil der Spanne (0 bis 0,6, also −50 bis +10), ihre Pragmatischen liegen
        # damit bei +10 statt am Rand bei +50, den jetzt der neue Flügel hält (S)
        if "arab_haupt_teil" not in (os.environ.get("KT_AUS") or "").split(","): _haupt.setdefault("teil", {})["R"] = [0.0, 0.6]
        E["A"]["fluegel/Arabische Bürger"] = _alt + [{"name": "Islamisch-Konservative", "anteil": ARAB_KONS_ANTEIL,
            "richtung": {"W": 0, "R": 1, "S": 0, "F": 1, "N": 0}, "teil": {"R": [0.6, 1.0]}}]
        # R4 a (Folgeauftrag zu v34, Vorschlag, Werte S, KT_AN=fluegel_gewicht). Religion ist für die Islamisch-Konservativen Kernachse
        # (30 statt 20, Bruch 2021 auch über LGBTQ), dafür Nation 25 statt 30 und Wirtschaft 20 statt 25 (Summe 100 wie das Milieu)
        if "fluegel_gewicht" in (os.environ.get("KT_AN") or "").split(","):
            E["A"]["fluegel/Arabische Bürger"][-1]["gewichte"] = {"W": 20, "R": 30, "S": 20, "F": 5, "N": 25}
# 269 (Nachtrag 4 zum Folgeauftrag zu v32, Punkt A, von Pascal entschieden, Anteile und Lagen S). Radikale Flügel am Rand der Spanne in
# der Richtung, in der das Milieu radikal wird. Traditionelle, Radikale Rechte 8 % aus dem Nationalen Flügel. Quelle IDI, 2021 wählten
# 4 % der Traditionellen die Liste Religiöser Zionismus mit Otzma, 2022 14 % (en.idi.org.il/articles/64807). Der Flügel ist das
# Potenzial am Rand, ein Teil davon wählt Likud, Start deshalb zwischen beiden Werten. Säkulare Peripherie, Säkulare Radikale Rechte
# 3 % aus dem bisherigen Flügel. Quelle, nur 5 % der Wähler von Religiöser Zionismus 2021 nannten sich säkular (Times of Israel, AIJAC),
# Otzma wählten vor allem junge Männer aus der Peripherie, auch säkulare Soldaten (Jewish Insider, Oktober 2022). Beide bei Sicherheit
# und Nation am oberen Ende, bei Freiheit Richtung Ordnung, bei Religion in der Mitte der Spanne (traditionell, nicht theokratisch).
# Die Spanne bei Sicherheit reicht dafür bis +100 (vorher Traditionelle +90, Peripherie +80), Otzma steht bei +100, die Partei wird
# nicht verschoben. Die übrigen Flügel behalten über ihren Teil der Spanne genau ihre bisherige Lage in Punkten. Drusen, Gegenflügel
# Arabisch-Nationale 12 % aus dem bisherigen Flügel, wie 173 in Punkten der Achse jenseits der Spanne (Sicherheit −70 bis −10, Nation
# −60 bis −10, Freiheit −40 bis 0, Wirtschaft Sozialstaat). Quelle IDI, die Vereinte Liste bekam bei den Drusen im April 2019 11,4 %
# (Hadash und Balad getrennt), im September 2019 nach dem Nationalstaatsgesetz 21,1 % (en.idi.org.il/articles/30961). Wachstum über die
# Regel für alle Flügel (milieus.fluegel_verschieben, mit 269 auch für Flügel in Punkten). Schalter KT_AUS=radikal_fluegel
RADIKAL_FL = "radikal_fluegel" not in (os.environ.get("KT_AUS") or "").split(",")
if RADIKAL_FL:
    import copy as _cp4
    def _teil_neu(f, a, lo_alt, hi_alt, lo_neu, hi_neu):
        t0, t1 = f.get("teil", {}).get(a, (0.0, 1.0)); w = hi_alt - lo_alt
        p0, p1 = lo_alt + w * t0, lo_alt + w * t1
        f.setdefault("teil", {})[a] = [(p0 - lo_neu) / (hi_neu - lo_neu), (p1 - lo_neu) / (hi_neu - lo_neu)]
    # Start mit dem Wert von 2021 (IDI, 4 % der Traditionellen für Religiöser Zionismus mit Otzma), Peripherie halb so viel. Mit 8 und
    # 3 % (v350) kam Otzma schon 2019 auf 3,9 % bei den Traditionellen und der Likud verlor 2022 zu viel (25 statt Band), mit 4 und 1,5 %
    # (v354) bleibt der Likud im Band (S, Messwerte KT_RAD_TRAD, KT_RAD_PERI)
    _RT = float(os.environ.get("KT_RAD_TRAD", "0.04")); _RP = float(os.environ.get("KT_RAD_PERI", "0.015"))
    # Die Spanne zu erweitern (Auftrag A b) brach die Startwahl, Yachad kam auf 3,6 % der Stimmen bei Ausgangswert −10,8 und war nicht zu
    # eichen, weil mit der Spanne auch die Lage der Kandidaten („einer von uns“) wandert. Deshalb liegen die radikalen Flügel wie bei 173
    # in Punkten der Achse jenseits der Spanne, die Spanne bleibt (Frage FO). Schalter KT_AN=radikal_spanne für die erweiterte Spanne
    _SPANNE_ERW = "radikal_spanne" in (os.environ.get("KT_AN") or "").split(",")
    for _m, _anteil, _aus, _name in (("Traditionelle", _RT, "Nationaler Flügel", "Radikale Rechte"), ("Säkulare Peripherie", _RP, None, "Säkulare Radikale Rechte")):
        _lo, _hi = D0["spannen"][_m]["S"][:2]
        _alt = _cp4.deepcopy(E["A"].get("fluegel/" + _m) or D0["fluegel"][_m])
        if _SPANNE_ERW:
            for _f in _alt:
                if "bereich" in _f and "S" in _f["bereich"]: continue
                _teil_neu(_f, "S", _lo, _hi, _lo, 100.0)
        _quelle = next((f for f in _alt if (f["name"] == _aus if _aus else "bereich" not in f)), None)
        if _quelle is not None and _quelle["anteil"] > _anteil:
            _quelle["anteil"] -= _anteil
            _sp = D0["spannen"][_m]
            _ber = {"S": [84.0, 100.0], "N": [_sp["N"][0] + 0.7 * (_sp["N"][1] - _sp["N"][0]), _sp["N"][1]],
                    "F": [_sp["F"][0] + 0.6 * (_sp["F"][1] - _sp["F"][0]), _sp["F"][1]],
                    "R": [_sp["R"][0] + 0.3 * (_sp["R"][1] - _sp["R"][0]), _sp["R"][0] + 0.7 * (_sp["R"][1] - _sp["R"][0])]}
            E["A"]["fluegel/" + _m] = _alt + [{"name": _name, "anteil": _anteil, "richtung": {"W": 0, "R": 0, "S": 1, "F": 1, "N": 1}, "bereich": _ber}]
            if _SPANNE_ERW: E["A"]["spannen/" + _m + "/S"] = [_lo, 100.0] + list(D0["spannen"][_m]["S"][2:])
    _alt = _cp4.deepcopy(E["A"].get("fluegel/Drusen") or D0["fluegel"]["Drusen"])
    _h = next((f for f in _alt if "bereich" not in f), None)
    if _h is not None and _h["anteil"] > 0.12:
        _h["anteil"] -= 0.12
        E["A"]["fluegel/Drusen"] = _alt + [{"name": "Arabisch-Nationale", "anteil": 0.12, "richtung": {"W": -1, "R": 0, "S": -1, "F": -1, "N": -1},
            "bereich": {"S": [-70, -10], "N": [-60, -10], "F": [-40, 0], "W": [-70, -40]}}]
# 314 (Nachtrag 3 zu Folgeauftrag zu v40, Punkt 2, Entscheidung von Pascal vom 14. Dezember 2026, Anteil und Lage S, Schalter
# KT_AN=sek_antiklerikal, nach der Messung Standard). Antiklerikaler Flügel der Säkularen Peripherie, säkular, rechts und gegen die Macht
# der Haredim, über den vorhandenen Mechanismus (Flügel mit Bereich in Punkten der Achse wie 173). Religion −80 bis −60, sodass
# Lieberman (−70) und Lapid (−65) dort liegen, auf den übrigen Achsen wie die Säkulare Peripherie. Anteil 4 % aus dem Hauptflügel (Pascal 15. Dezember 2026, vorher 7 % an der Startwahl 2015 geeicht,
# YB in der Peripherie 17 %, Messwert KT_SEK_ANTI, mit 15 % kam YB auf 18,7 % und der Likud verlor dort 3,9 Punkte).
# Quellen, IDI Wahlstudie 1/2019, Säkulare Juden 25 % rechts und 20 % Mitte-rechts, Rafi Smith (bei Hiddush 2019) die säkulare Rechte
# 10 bis 15 % aller Stimmen, viele davon Russischsprachige, IDI 79 % der Säkularen für den Wehrdienst der Haredim. Bindung wie 173
# der kleinste Wert der vorhandenen Flügel (unten bei vg_fluegel)
# FBD und FAY (Pascal 15. Dezember 2026, 324), Standard mit Anteil 4 %. Messschalter KT_AUS=sek_antiklerikal
SEK_ANTIKLERIKAL = "sek_antiklerikal" not in (os.environ.get("KT_AUS") or "").split(",")
SEK_ANTI_ANTEIL = float(os.environ.get("KT_SEK_ANTI", "0.04"))   # FBD, 4 % (YB 2015 in der Peripherie 16,5 %, Likud −0,9)
if SEK_ANTIKLERIKAL:
    import copy as _cp5
    _alt = _cp5.deepcopy(E["A"].get("fluegel/Säkulare Peripherie") or D0["fluegel"]["Säkulare Peripherie"])
    _q = next((f for f in _alt if "bereich" not in f), None)
    if _q is not None and _q["anteil"] > SEK_ANTI_ANTEIL:
        _q["anteil"] -= SEK_ANTI_ANTEIL
        E["A"]["fluegel/Säkulare Peripherie"] = _alt + [{"name": "Antiklerikale Rechte", "anteil": SEK_ANTI_ANTEIL,
            "richtung": {"W": 0, "R": -1, "S": 1, "F": 0, "N": 1}, "bereich": {"R": [-80.0, -60.0]}}]
# 223 (Folgeauftrag 2 zu v24, Punkt 3, unkritisch, eingeschaltet, Entscheidung offen, Werte S). Fans des Programms von Zehut, ein kleiner
# Flügel „Nationalliberale“ nahe an Zehut (national, wirtschaftsliberal, gegen religiösen Zwang) in den jüdischen Milieus außer den
# Ultraorthodoxen, bei den Nationalreligiösen größer. Größe aus den Ortsdaten April 2019 (uebergabe/diag/echt/zehut_orte.py, 744
# jüdische Orte, Regression nach Stimmen gewogen): Zehut je Wähler etwa 2,4 % bei den übrigen Juden, etwa 10 % bei Wählern der
# nationalreligiösen Listen, 0,7 % bei den Haredim, nach Orten gestaffelt 2,3 % (unter 5 % nationalreligiös) bis 6,0 % (ab 30 %), nach
# dem Anteil von Yisrael Beiteinu nur 2,8 bis 3,2 %. Anteil 2 % je Milieu, Nationalreligiöse 6 %, die übrigen Flügel geben anteilig ab.
# Lage in Punkten der Achse (Mechanismus 173), angehängt als letzter Flügel, die Bindung bekommt nach 173 den kleinsten Wert der
# vorhandenen Flügel. Schalter KT_AUS=zehut_fluegel
ZEHUT_FL = "zehut_fluegel" in (os.environ.get("KT_AN") or "").split(",")   # gemessen v223, bricht die feste Prüfung test_richtung, aus (an mit KT_AN=zehut_fluegel)
# Vorschlag zu Frage FDQ (Folgeauftrag zu v60, Punkt 2 a, Schalter KT_AN=zehut_fl_nr, nicht im Standard). Bei den Nationalreligiösen liegt
# der Flügel Nationalliberale in der Religion im unteren Teil der Spanne des Milieus (30 bis 50) statt bei −60 bis −20, außerhalb der
# Spanne (30 bis 80). Feiglins Basis war religiös, gegen die Macht des Rabbinats, nicht säkular (Manhigut Yehudit, „authentische jüdische
# Werte“). Mit −60 bis −20 wählen diese Wähler 2015 Likud, bei den kompromisslosen Nationalreligiösen liegt der Likud dann vor Otzma
ZEHUT_FL_NR = "zehut_fl_nr" in (os.environ.get("KT_AN") or "").split(",")
ZEHUT_FL_ANTEIL = {"Säkulares Zentrum": 0.02, "Säkulare Peripherie": 0.02, "Traditionelle": 0.02, "Russischsprachige": 0.02, "Nationalreligiöse": 0.06}
# 404 (Nachtrag 1 zu Folgeauftrag zu v61, Punkt a, Größe des Flügels nach der Rechnung, Werte aus der Messung). KT_ZEHUT_FL_GROESSE als
# JSON {Milieu: Anteil} ersetzt die Größen, die übrigen Flügel geben wie in 223 anteilig ab
if os.environ.get("KT_ZEHUT_FL_GROESSE"): ZEHUT_FL_ANTEIL.update(json.loads(os.environ["KT_ZEHUT_FL_GROESSE"]))
if ZEHUT_FL:
    import copy as _cp2
    for _m, _x in ZEHUT_FL_ANTEIL.items():
        _alt = _cp2.deepcopy(E["A"].get("fluegel/" + _m) or D0["fluegel"][_m])
        for _f in _alt: _f["anteil"] = _f["anteil"] * (1.0 - _x)
        E["A"]["fluegel/" + _m] = _alt + [{"name": "Nationalliberale", "anteil": _x, "richtung": {"W": 1, "R": -1, "S": 1, "F": -1, "N": 1},
            "bereich": {"W": [60.0, 100.0], "R": ([30.0, 50.0] if (_m == "Nationalreligiöse" and ZEHUT_FL_NR) else [-60.0, -20.0]), "S": [70.0, 100.0], "F": [-70.0, -30.0], "N": [70.0, 100.0]}}]
# 376 (Nachtrag 1 zu Folgeauftrag zu v53, Entscheidung Pascal, Datenkorrektur nach vorhandenen Regeln 65 und 74, Werte S mit Quelle,
# Schalter KT_AN=fluegel_mitte). Flügel Mitte, wo die Quellen eine Mitte zeigen, die kein Flügel abbildet. Selbsteinstufung IDI Wahlumfrage
# 1/2019 (Juden), nicht religiöse Traditionelle links 3, Mitte-links 7, Mitte 17, Mitte-rechts 23, rechts 46 %, religiöse Traditionelle
# 0, 5, 8,5, 14, 71 %, Säkulare 13, 10, 26, 20, 25 %. Traditionelle aus beiden nach ihrer Größe (CBS 2018, nicht religiös etwa 21 %, religiös
# etwa 12 % der Juden), Mitte 14 %, Mitte-links und links 8 %, rechts und Mitte-rechts 75 %. Der Flügel Mitte bekommt 0,14, je 0,07 aus dem
# Nationalen Flügel (0,59 auf 0,52) und den Tauben (0,15 auf 0,08, sie stehen für Mitte-links und links). Säkulare aus Säkularem Zentrum,
# Säkularer Peripherie und Russischsprachigen nach ihrer Größe, im Modell Mitte 25 % (Liberale Mitte, Säkular-liberale Mitte der
# Russischsprachigen), echt 26 % (ohne Weiß nicht 28 %), rechts 53 statt 48 %. Die Säkulare Peripherie hat als einzige keine Mitte, sie
# bekommt 0,15 aus ihrem Hauptflügel. Lage, wie der Flügel, aus dem er kommt, nur bei Sicherheit in der Mitte (Richtung 0, Teil der Spanne
# Traditionelle 0,2 bis 0,5, also +2 bis +35, Peripherie 0 bis 0,5, also 0 bis +40), zwischen Yesh Atid (+5), Kulanu (+30) und Likud (+65).
# Angehängt als letzter Flügel, Bindung je Zelle aus der Eichung wie jede Zelle (eich_bindung.py)
FLUEGEL_MITTE = "fluegel_mitte" in (os.environ.get("KT_AN") or "").split(",")
MITTE_DEF = {"Traditionelle": dict(anteil=0.14, aus={"Nationaler Flügel": 0.07, "Tauben": 0.07}, vorbild="Nationaler Flügel", teil_S=[0.2, 0.5]),
             "Säkulare Peripherie": dict(anteil=0.15, aus={"einziger": 0.15}, vorbild="einziger", teil_S=[0.0, 0.5])}
# 378 (Nachtrag 2 zu Folgeauftrag zu v53, Entscheidung Pascal, Datenkorrektur nach 65 und 74, Werte S mit Quelle, Schalter
# KT_AN=fluegel_quellen, ersetzt 376). Flügel in beide Richtungen nach der Selbsteinstufung (IDI 1/2019), ohne doppelte Flügel, vorhandene
# Flügel werden angepasst. Säkulare nach Abzug der Russischsprachigen (rechts und Mitte-rechts 80 %, ToI 2015 62 %, Khanin 75 bis 80 %)
# auf Säkulares Zentrum und Säkulare Peripherie, die rechte Seite im Säkularen Zentrum nach Tel Aviv (April 2019 Likud 19, Zehut 2,
# rechte Listen zusammen etwa 25 %, 2015 Likud 18 %). Säkulares Zentrum Friedenslager 0,45 (links und Mitte-links), Liberale Mitte 0,30
# (Mitte), Falken 0,25 (Mitte-rechts und rechts, eigener Flügel statt Gegenflügel, Hauptpartei aus der Eichung). Säkulare Peripherie
# Tauben 0,15, Mitte 0,34, rechte Flügel zusammen 0,51. Traditionelle wie 376. Nationalreligiöse Moderate 0,11 (Mitte, IDI Religiöse 11 %),
# Hauptströmung 0,77
FLUEGEL_QUELLEN = "fluegel_quellen" in (os.environ.get("KT_AN") or "").split(",")
if FLUEGEL_QUELLEN:
    FLUEGEL_MITTE = True
    MITTE_DEF = {"Traditionelle": MITTE_DEF["Traditionelle"],
                 "Säkulare Peripherie": dict(anteil=0.34, aus={"einziger": 0.34}, vorbild="einziger", teil_S=[0.0, 0.5])}
QUELLEN_SETZEN = {"Säkulares Zentrum": {"Friedenslager": 0.45, "Liberale Mitte": 0.30, "Falken": 0.25},
                  "Nationalreligiöse": {"Hauptströmung": 0.77, "Moderate": 0.11}}
if FLUEGEL_QUELLEN:
    import copy as _cp7
    for _m, _d in QUELLEN_SETZEN.items():
        _alt = _cp7.deepcopy(E["A"].get("fluegel/" + _m) or D0["fluegel"][_m])
        for _f in _alt:
            if _f["name"] in _d: _f["anteil"] = _d[_f["name"]]
        E["A"]["fluegel/" + _m] = _alt
if FLUEGEL_MITTE:
    import copy as _cp6
    for _m, _d in MITTE_DEF.items():
        _alt = _cp6.deepcopy(E["A"].get("fluegel/" + _m) or D0["fluegel"][_m])
        _vb = next(f for f in _alt if f["name"] == _d["vorbild"])
        _neu = {"name": "Mitte", "anteil": _d["anteil"], "richtung": dict(_vb["richtung"], S=0), "teil": dict(_cp6.deepcopy(_vb.get("teil", {})), S=list(_d["teil_S"]))}
        # 384 (Vorschlag zu Frage FCZ, Schalter KT_AN=mitte_ohne_richtung). Die Mitte nach der Selbsteinstufung hat kein hartes Ende, keine
        # Richtung auf keiner Achse. Vorher erbte sie die Richtung ihres Vorbilds außer bei Sicherheit
        if "mitte_ohne_richtung" in (os.environ.get("KT_AN") or "").split(","): _neu["richtung"] = {k_: 0 for k_ in _vb["richtung"]}
        for _f in _alt:
            if _f["name"] in _d["aus"]: _f["anteil"] = _f["anteil"] - _d["aus"][_f["name"]]
        E["A"]["fluegel/" + _m] = _alt + [_neu]
# 383 (Nachtrag 1 zu Folgeauftrag zu v54, Vorschlag zu Frage FCY, Datenkorrektur nach der Regel aus Nachtrag 2 zu v53, jeder Teil der
# Selbsteinstufung gehört genau einem Flügel, Schalter KT_AN=fluegel_lage_s, nur mit 378). Die rechten Flügel (rechts und Mitte-rechts) lagen
# bei Sicherheit über der ganzen Spanne, ihre Pragmatischen also links der Mitte (Traditionelle, Nationaler Flügel +7,5, Sozialer Flügel −1,
# Mitte +2 bis +35). Sie liegen jetzt oberhalb der Mitte, bis zur Radikalen Rechten
LAGE_S_RECHTS = {"Traditionelle": {"Nationaler Flügel": [0.5, 0.95], "Sozialer Flügel": [0.5, 0.95]},
                 "Säkulare Peripherie": {"einziger": [0.5, 1.0], "Antiklerikale Rechte": [0.5, 1.0]},
                 "Russischsprachige": {"einziger": [0.37, 1.0]}}
if FLUEGEL_QUELLEN and "fluegel_lage_s" in (os.environ.get("KT_AN") or "").split(","):
    import copy as _cp8
    for _m, _d in LAGE_S_RECHTS.items():
        _alt = _cp8.deepcopy(E["A"].get("fluegel/" + _m) or D0["fluegel"][_m])
        for _f in _alt:
            if _f["name"] in _d: _f["teil"] = dict(_f.get("teil", {}), S=list(_d[_f["name"]]))
        E["A"]["fluegel/" + _m] = _alt
# Wahlmodell 1.2 (Pascal, 31. Dezember 2026). Kleiner Flügel der Angepassten bei den arabischen Bürgern, näher an der Mitte des Landes, mit
# dem Blick der Säkularen Peripherie auf fremde Parteien. Anteil 5 % aus der Hauptströmung (S), Vorbild der Likud mit etwa 3 % in
# arabischen Orten 2015. Messwert KT_ANGEPASST
from . import wahlneu as _WN
ANGEPASST = float(os.environ.get("KT_ANGEPASST", "0.05"))
if _WN.AN and ANGEPASST > 0:
    import copy as _cp9
    _alt = _cp9.deepcopy(E["A"].get("fluegel/Arabische Bürger") or D0["fluegel"]["Arabische Bürger"])
    _h9 = max(_alt, key=lambda f: f["anteil"]); _h9["anteil"] -= ANGEPASST
    E["A"]["fluegel/Arabische Bürger"] = _alt + [{"name": "Angepasste", "anteil": ANGEPASST, "verwandt": "Säkulare Peripherie", "richtung": {"W": 0, "R": 0, "S": 0, "F": 0, "N": 0},
        "bereich": {"S": [0, 40], "N": [0, 40], "R": [-30, 20], "F": [-20, 10], "W": [-30, 30]}}]
M = Modell(aendern(D0, E["A"]))
def vorb(PP, ohne_punkte=False):
    # Streuung je Milieu. Laufzeit: die Geometrie rechnet jede Gruppe gleich mit ihrem Faktor (vorher das ganze Modell je Faktor).
    # Die Felder der Geometrie liegen im Zwischenspeicher und sind schreibgeschützt
    return M.vorbereiten(PP, sdf=SDF or None, ohne_punkte=ohne_punkte)
def _v2_frei(V2):
    """Ausnahme-Wähler (Patronage). Laufzeit: bei patronage3 zählen für sie weder Positionen noch Vorauswahl noch Bindung, ihr Nutzen
    ist an jeder Stützstelle gleich. Die Felder haben deshalb nur eine Spalte, gezählt wird am Ende mit denselben Gewichten in
    derselben Reihenfolge (gleiches Ergebnis)."""
    if V2 is None or not AUSN_FREI: return
    g_, p_ = V2["issue"].shape[:2]
    if AUSN_FREI == "patronage3":
        V2["ok"] = np.ones((g_, p_, 1), dtype=bool); V2["issue"] = np.zeros((g_, p_, 1)); V2["konz"] = None; V2["konz_f"] = None; return
    V2["ok"] = np.ones(V2["issue"].shape, dtype=bool)
    if AUSN_FREI in ("patronage", "patronage2"): V2["issue"] = np.zeros_like(V2["issue"])
AKT = bool(EXTRA.pop("aktuell", False)); P.pop("aktuell", None)
FIX_UT = EXTRA.pop("fix_ut", None); P.pop("fix_ut", None)
REG = {"Likud", "Yisrael Beiteinu", "Jüdisches Heim", "Tkuma", "Yesh Atid", "Hatnua"}
cwv = np.array([P["cw_" + a] for (m, a) in GRUPPEN])
GOV = np.array([[-cwv[g] * (p in REG) for p in PARTEIEN] for g in range(len(GRUPPEN))])
THEMEN = {  # Gesetz: (Achse, Haltung je Milieu aus Spanne und Status quo, Lebenslagen oder Kerninteresse)
  "Nationalstaatsgesetz": ("N", {"Säkulares Zentrum": -1, "Säkulare Peripherie": 1, "Traditionelle": 1, "Nationalreligiöse": 1,
                                  "Ultraorthodoxe": 1, "Russischsprachige": 1, "Arabische Bürger": -1, "Drusen": -1}),
  "Wehrdienst für Ultraorthodoxe": ("R", {"Säkulares Zentrum": 1, "Säkulare Peripherie": 1, "Traditionelle": 1, "Nationalreligiöse": 1,
                                  "Ultraorthodoxe": -1, "Russischsprachige": 1, "Arabische Bürger": 0, "Drusen": 1}),
  "Subventionen": ("W", {"Säkulares Zentrum": -1, "Säkulare Peripherie": 1, "Traditionelle": 1, "Nationalreligiöse": -1,
                                  "Ultraorthodoxe": 1, "Russischsprachige": -1, "Arabische Bürger": 1, "Drusen": 1})}
KI = {k["gesetz"]: k for k in M.D["kerninteressen"]}
def stufe_f(m, x):
    w = M.D["gewichte"][m][x]; return 1.0 if w >= 30 else (2 / 3 if w >= 20 else 1 / 3)
TOP = np.zeros((len(GRUPPEN), len(PARTEIEN)))
for gz, (ax, hal) in THEMEN.items():
    k = KI[gz]
    for g, (m, a) in enumerate(GRUPPEN):
        f = 1.0 if m in k["milieus"] else stufe_f(m, ax)
        for j, p in enumerate(PARTEIEN):
            TOP[g, j] += f * cwv[g] * hal[m] * k["parteien"][KURZ[p]]
V = vorb(P)
AUSN_FREI = EXTRA.pop("ausn_frei", False); P.pop("ausn_frei", None)
V2 = vorb({k: v for k, v in P.items() if k not in ("rel_grenze", "klientel", "rel_grenze_anteil")}, ohne_punkte=bool(AUSN_FREI)) if AUSN else None
_v2_frei(V2)
s_g = np.array([AUSN.get(m + "|" + a, AUSN.get(m, 0.0)) for (m, a) in GRUPPEN])
KAND = {"Säkulares Zentrum": ["Awoda", "Hatnua", "Yesh Atid", "Meretz", "Likud"],
        "Säkulare Peripherie": ["Likud", "Awoda", "Yisrael Beiteinu", "Yesh Atid", "Shas"],
        "Traditionelle": ["Likud", "Shas", "Awoda", "Yesh Atid", "Yachad"],
        "Nationalreligiöse": ["Jüdisches Heim", "Tkuma", "Likud", "Otzma"],
        "Ultraorthodoxe": ["UTJ", "Shas", "Yachad"],
        "Russischsprachige": ["Yisrael Beiteinu", "Likud", "Yesh Atid", "Awoda"],
        "Arabische Bürger": ["Hadash", "Ra'am", "Balad", "Ta'al", "Awoda", "Meretz"],
        "Drusen": ["Likud", "Yisrael Beiteinu", "Awoda", "Hadash", "Shas"]}
ANKER = {"Säkulares Zentrum": "Awoda", "Säkulare Peripherie": "Likud", "Traditionelle": "Likud", "Nationalreligiöse": "Jüdisches Heim",
         "Ultraorthodoxe": "UTJ", "Russischsprachige": "Yisrael Beiteinu", "Arabische Bürger": "Hadash"}
# 357 (Vorschlag, Frage FCC, Schalter KT_AN=anker_2013). Fest auf der Obergrenze steht die Hauptpartei nur, wenn sie an der letzten
# Wahl vor dem Start (2013) im Milieu vorn lag. Tel Aviv 2013 Yesh Atid 20,7 % vor Likud Beitenu (Awoda dahinter), landesweit Ra'am-Ta'al
# 3,65 % vor Hadash 2,99 %. Dort kein fester Anker, der Wert wird wie die übrigen geeicht (eich_bindung.py), die Altersregel bleibt
if "anker_2013" in (os.environ.get("KT_AN") or "").split(","):
    for _m in ("Säkulares Zentrum", "Arabische Bürger"): ANKER.pop(_m, None)
PAARE = [(m, p) for m in KAND for p in KAND[m]]
VGM = EXTRA.pop("vg_mod", {}) if "vg_mod" in EXTRA else {}
P.pop("vg_mod", None)
f0 = np.array([VGM.get(m + "|" + p, E["vg"].get(m, {}).get(p, 0.2)) for m, p in PAARE])
cap = V["cap"]
def B_aus(f):
    B = np.zeros((len(GRUPPEN), len(PARTEIEN)))
    for (m, p), x in zip(PAARE, f):
        for a in ANT:
            g = GRUPPEN.index((m, a)); B[g, PARTEIEN.index(p)] = cap[g] * x
    return B
STADT_Y = {c: anteile(np.array([R[L] for L in LN], float)) for c, R in STAEDTE.items()}
SEK_Y = {k: anteile(np.array([R[L] for L in LN], float)) for k, R in SEKTOREN.items()}
def setze(f, asc):
    # Der Ausgangswert gilt je Partei und nicht je Liste (Doc, Parteiidentifikation). Jede Partei bekommt ihren eigenen Wert direkt
    # im Nutzen, die Liste hat keinen eigenen mehr. Ein Wert je Liste (bei der Eichung des Starts und beim Zufall am Wahltag) zählt
    # bei allen Parteien der Liste gleich. In Milieus ohne eigene Partei wirkt der Ausgangswert nicht. Vorher hing ein Teil an der
    # Liste und ein Teil an der Partei. Stellten dieselben Partner ihre Liste in anderer Reihenfolge neu auf, galt sie als neue Liste,
    # Otzma verlor seinen Abzug (−0,34) und bekam bei den Nationalreligiösen den vollen Wert der Liste (+0,56)
    ascd = dict(zip(LN, asc)); lvon = {p: L for L in LN for p in LISTEN[L]}
    eig = {z for zs in _mm.ZIELMILIEUS.values() for z in zs}
    Q = dict(P, fix_B=B_aus(f).tolist(), asc={})
    def _wirkt(m, p):
        if _WN.AN: return True   # Wahlmodell 1.2, der Ausgangswert gilt überall gleich, sonst zieht er eine Partei in wenigen Milieus zu weit weg
        z = _mm.ZIELMILIEUS.get(p) if ASC_NUR_ZIEL else None
        return (m in z) if z else (m in eig)
    # Frage EI (Folgeauftrag zu v28, Schritt 2a, Standard aus, an mit KT_AN=neuheit_breit). Der Neuheitsbonus wirkt in jedem Milieu
    # mit eigener Partei, nicht nur in den Zielmilieus der neuen Partei. Ob sie dort gewählt wird, entscheidet wie immer die Vorauswahl
    Q["asc_versatz"] = [[(float(ascd.get(lvon.get(p), 0.0)) + ASC_VERSATZ.get(p, 0.0)) if _wirkt(m, p)
                         else (NEU_REST.get(p, 0.0) if NEU_BREIT and m in eig else 0.0)
                         for p in PARTEIEN] for (m, a) in _mm.GRUPPEN]
    # Berichtigung nach dem Doc (Folgeauftrag zu v60, Punkt 3, Schalter KT_AN=aus_ueberall). Eine aufgelöste Partei und eine Partei, die
    # auf diese Wahl verzichtet, steht in keinem Milieu zur Wahl. Bisher wirkte der Abzug (AUS) nur in ihren Zielmilieus, anderswo wählten
    # sie weiter Wähler, Zehut nach der Auflösung 0,77 % in 65 von 65 Fällen (G8), Hatnua nach dem Verzicht 0,19 %
    if AUS_UEBERALL and AUS_PARTEIEN:
        Q["asc_versatz"] = [[(-50.0 if p in AUS_PARTEIEN else x) for p, x in zip(PARTEIEN, z)] for z in Q["asc_versatz"]]
    t = globals()["_teilung"]() if "_teilung" in globals() and "teilung" not in _os_aus() else None
    if t is not None: Q["teilung"] = t.tolist()   # v337 (Lücke 5) ähnliche Parteien und Sichtbarkeit
    if t is not None and TEILUNG_F[0] is not None: Q["teilung_f"] = TEILUNG_F[0]
    if WAHLKAMPF: Q["wk"] = [[WAHLKAMPF.get((m, p), 0.0) for p in PARTEIEN] for (m, a) in _mm.GRUPPEN]   # v337 (D) Zuspruch
    if WIRK: Q["wirk"] = [WIRK.get(p, 0.0) for p in PARTEIEN]   # v337 (C) Wirksamkeit
    if WIRK:   # v338 (Entscheidung vom 4. Dezember 2026) wer einem Rat folgt, wählt dessen Partei auch an der Hürde, sie ist für ihn die einzige in Reichweite
        Q["wirk"] = [[0.0 if (m == "Ultraorthodoxe" and (an in ("prinz", "kompr") or _mm._rat_nach_fluegel(M.D, m)) and p in _mm.RAT) else WIRK.get(p, 0.0) for p in PARTEIEN] for (m, an) in _mm.GRUPPEN]   # 161 (C 1) mit Flügeln alle Anteile (Ü, auch der kleine nationale Flügel)
    if AKT: Q["zusatz"] = (UT[0] * GOV + UT[1] * TOP).tolist()
    if ZUSATZ is not None: Q["zusatz"] = ZUSATZ.tolist()   # Laune bei der Wahl (Spielkern)
    if globals().get("NEU_SOG"):   # 350, Sog neuer Parteien je Gruppe
        Q["zusatz"] = (np.array(Q["zusatz"]) if Q.get("zusatz") is not None else 0.0) + neu_sog_matrix()
    if REG_AN and REG_CHANCE and AMT_AKTIV[0]:   # 293 (R3)
        Q["zusatz"] = (np.array(Q["zusatz"]) if Q.get("zusatz") is not None else 0.0) + float(AMT_AKTIV[0]) * reg_matrix()
    if AMT_KAND and AMT_AKTIV[0] and "amt" not in _os_aus():   # v338 (Befund 106) Wahl des Regierungschefs, nur im Wahlkampf (Befund 117)
        _am = float(AMT_AKTIV[0]) * amt_matrix()
        Q["zusatz"] = (np.array(Q["zusatz"]) if Q.get("zusatz") is not None else 0.0) + _am
        if RAT_TREU: Q["amt_rat"] = _am   # 396, der Bonus wird in modell.gleichgewicht für Wähler einer Partei mit Rat abgezogen
    if RETT and RETT_K and "rettung" not in _os_aus():   # Rettung an der Hürde (Vorschlag, Entscheidung offen)
        Q["zusatz"] = (np.array(Q["zusatz"]) if Q.get("zusatz") is not None else 0.0) + rett_matrix()
    if STREIT_AN and STREIT:
        _st = np.array([-STREIT_K * STREIT.get(p, 0.0) / 100.0 for p in PARTEIEN])
        if _st.any(): Q["zusatz"] = (np.array(Q["zusatz"]) if Q.get("zusatz") is not None else 0.0) + np.repeat(_st[None, :], len(_mm.GRUPPEN), 0)
    V["konz_f"] = M._konz_f(V["issue"].shape[2] // 243)   # die Bindung je Zelle kann sich seit der Vorbereitung geändert haben
    if _WN.AN:
        # die Söge, die Rettung und der Abzug an der Hürde stecken im neuen Modell, hier zählen nur Laune, Neuheit und Streit als Zufriedenheit
        zs = ZUSATZ if ZUSATZ is not None else np.zeros((len(_mm.GRUPPEN), len(PARTEIEN)))
        fest = np.zeros(zs.shape)
        if globals().get("NEU_SOG"): fest = fest + neu_sog_matrix()
        if STREIT_AN and STREIT: fest = fest + np.array([-STREIT_K * STREIT.get(p, 0.0) / 100.0 for p in PARTEIEN])[None, :]
        Q["zusatz"] = zs; Q["asc_versatz"] = np.array(Q["asc_versatz"], float) + fest
        M.R = _WN.rechne(Q, V); return
    R1 = M.gleichgewicht(Q, V)
    if V2 is not None:
        if AUSN_FREI == "patronage3":
            Q_ = dict(Q, fix_B=np.zeros((len(GRUPPEN), len(PARTEIEN))).tolist(), asc={}, asc_versatz=None, gamma=0.0, lam_neg=0.0, zusatz=None)
        elif AUSN_FREI == "patronage2":
            Q_ = dict(Q, fix_B=np.zeros((len(GRUPPEN), len(PARTEIEN))).tolist())
        else:
            Q_ = Q
        R2 = M.gleichgewicht(Q_, V2)
        for k in ("share_L", "share_P"):
            R1[k] = (1 - s_g[:, None]) * R1[k] + s_g[:, None] * R2[k]
        R1["verf"] = (1 - s_g) * R1["verf"] + s_g * R2["verf"]
    if AUS_UEBERALL and AUS_PARTEIEN:   # 221 auch die Wähler ohne Bindung an Milieu und Partei (R2) wählen keine Partei, die es nicht gibt
        for k, weg in (("share_P", [p in AUS_PARTEIEN for p in PARTEIEN]), ("share_L", [all(p in AUS_PARTEIEN for p in LISTEN[L]) for L in LN])):
            x = np.array(R1[k], float); weg = np.array(weg)
            if not weg.any() or x.shape[1] != len(weg): continue
            t_ = x.sum(1, keepdims=True); x[:, weg] = 0.0; r_ = x.sum(1, keepdims=True); R1[k] = x * np.where(r_ > 0, t_ / np.maximum(r_, 1e-12), 1.0)
    M.R = R1
UT = [0.0, 0.0]
NUT = 2 if (AKT and FIX_UT is None) else 0
if AKT and FIX_UT is not None: UT[:] = FIX_UT

X = json.load(open(os.path.join(_DATEN, "exakt_ar2.json"), encoding="utf-8"))
VG = np.array([X["vg"].get(m, {}).get(p, 0.0) for m, p in PAARE])
# Versuch zu 155 (Folgeauftrag zu v21, Punkt 2 b, hinter dem Schalter KT_AN=bindung_alter, gilt nicht). Die Bindung wächst nach der Regel des Docs ein Viertel
# des Wegs je Wahl. Eine Partei, die vor 2015 erst n Knessetwahlen mit Sitzen hinter sich hat, kann zum Start höchstens 1 − 0,75 hoch n
# ihrer Obergrenze haben. Die Eichung der Startbindung setzte dagegen in jeder Zelle die stärkste Partei auf die Obergrenze, Yesh Atid
# (gegründet 2012, eine Wahl) stand in der Liberalen Mitte bei allen drei Anteilen auf 100 %. Eine neue Partei der Mitte hatte dort
# deshalb fast keine Chance, obwohl gerade diese Wähler seit 2003 von Shinui zu Kadima zu Yesh Atid gewandert sind (Ü)
WAHLEN_VOR_2015 = {"Yesh Atid": 1, "Kulanu": 0}   # (Ü) gegründet 2012 und 2014. Angewandt nach dem Laden der Bindung je Zelle
# 381 (Folgeauftrag zu v54, Punkt 1 a, Daten mit Quelle, Schalter KT_AN=neu2015_doc). Die Regel im Doc (Abschnitt Parteiidentifikation,
# 1 minus 0,75 hoch Zahl der Knessetwahlen vor 2015) gilt für jede Partei, eingetragen waren nur Yesh Atid und Kulanu. Yachad gegründet
# 15. Dezember 2014 (Times of Israel, IDI), keine Wahl. Hatnua 27. November 2012 (IDI, Wikipedia), Wahl 2013. Otzma als Otzma LeYisrael
# 13. November 2012 (JPost, Jewish Virtual Library), Wahl 2013
if "neu2015_doc" in (os.environ.get("KT_AN") or "").split(","): WAHLEN_VOR_2015.update({"Yachad": 0, "Hatnua": 1})
# Otzma getrennt (Frage FDA). Mit Deckel 0,25 kippen die Kahanisten in test_richtung zu Tkuma (s556, Otzma prag 8, kompr 2 %)
if "neu2015_otzma" in (os.environ.get("KT_AN") or "").split(","): WAHLEN_VOR_2015.update({"Otzma": 1})
# Folgeauftrag zu v59, Punkt 3 (Nachtrag 1 zu v58 v2, Schalter KT_AN=ya_shinui). Yesh Atid als Fortsetzung von Shinui nach FDA, die
# Wahlgeschichte von Shinui ab 1999 zählt mit. Shinui 1999 6 Sitze, 2003 15, 2006 gescheitert (0,1 %), danach nicht mehr angetreten
# (IDI Shinui, Wikipedia Shinui), dazu Yesh Atid 2013. Vier Wahlen, Deckel 1 minus 0,75 hoch 4 = 0,68 statt 0,25
if "ya_shinui" in (os.environ.get("KT_AN") or "").split(","): WAHLEN_VOR_2015.update({"Yesh Atid": 4})
# Bindung je Gruppe und Flügel (Folgeauftrag zu v7, Punkt 2, Entscheidung offen). VG bleibt die Bindung des Milieus an die Partei
# (Mittel über Anteile und Flügel nach ihrem Gewicht), BIND_FL hält je Milieu und Partei den Faktor je Anteil und Flügel.
# Wert in der Zelle = VG mal Faktor, höchstens 1 (Anteil an der Obergrenze 50, 80, 100)
BIND_FL = _modell.BIND_FL
def fl_gewicht(m):
    """Gewicht jeder Zelle aus Anteil und Flügel im Milieu, Feld (3, Flügel), Summe 1."""
    a = np.array([M.D["anteile"][m].get(x, 0.0) for x in ANT], float); f = np.array([x["anteil"] for x in M.D["fluegel"][m]], float)
    g = a[:, None] * f[None, :]; return g / g.sum()
def fl_werte(m, p):
    """Bindung des Milieus m an die Partei p je Anteil und Flügel (Anteil an der Obergrenze, 0 bis 1), Feld (3, Flügel)."""
    v = float(VG[PAARE.index((m, p))]) if (m, p) in PAARE else 0.0
    k = BIND_FL.get((m, p))
    return np.minimum(1.0, v * (np.array(k, float) if k is not None else np.ones((len(ANT), len(M.D["fluegel"][m])))))
def fl_setzen(m, p, w):
    """Setzt die Bindung je Anteil und Flügel. VG wird das gewogene Mittel, BIND_FL der Faktor je Zelle."""
    global VG, PAARE
    w = np.clip(np.array(w, float), 0.0, 1.0)
    if w.ndim == 1: w = np.repeat(w[None, :], len(ANT), axis=0)
    v = float((fl_gewicht(m) * w).sum())
    if (m, p) in PAARE:
        VG = np.array(VG, float); VG[PAARE.index((m, p))] = v
    else:
        PAARE = list(PAARE) + [(m, p)]; VG = np.concatenate([np.array(VG, float), [v]])
    globals()["PAARE"] = PAARE; globals()["VG"] = VG
    if v > 0 and not np.allclose(w, v): BIND_FL[(m, p)] = w / v
    else: BIND_FL.pop((m, p), None)
if FLUEGEL_GEGEN and os.path.exists(os.path.join(_DATEN, "vg_fluegel_gegen.json")):
    _xg = json.load(open(os.path.join(_DATEN, daten_datei("vg_fluegel_gegen.json")), encoding="utf-8")); X["vg_fluegel"] = _xg["vg_fluegel"]   # 352
    # 215 (Folgeauftrag von Pascal vom 8. Dezember 2026, 22:39 Uhr, Punkt 3, Werte Ü aus Orts- und Umfragedaten), Standard aus, noch
    # nicht im Verlauf gemessen, an mit KT_AN=trad_bindung. Bei den Traditionellen ist der Likud dann in jedem Flügel die Hauptpartei,
    # auch im Sozialen Flügel (Standard dort Shas auf der Obergrenze und der Likud bei 0,09 bis 0,23). Shas hat im Sozialen Flügel den
    # Wert der Wahlgeschichte (0,5), im Nationalen Flügel die Hälfte des alten Werts. Anker, JPPI 47 bis 55 % der Traditionellen wählten
    # Likud, IDI 2021 Shas 10 % bei den religiösen Traditionellen, in Orten ohne große ultraorthodoxe Gemeinde holte Shas 2015 und 2019
    # 6 bis 12 % (Dimona, Kiryat Shmona, Afula, Ashkelon). Im Grundwert (ohne Ausgangswert) wählen die Traditionellen im Standard zu
    # 25 % Shas, Shas liegt im Land bei 10,1 %, mit 215 bei 16 % und 7,8 %. Braucht eine eigene Eichung des Wahltags
    if "trad_bindung" not in (os.environ.get("KT_AUS") or "").split(","):   # 215 im Standard (Bericht v24, v209), alte Werte mit KT_AUS=trad_bindung
        X["vg_fluegel"]["Traditionelle"]["Likud"] = [[1.0, 1.0, 0.933], [1.0, 1.0, 0.0], [1.0, 1.0, 0.0]]
        X["vg_fluegel"]["Traditionelle"]["Shas"] = [[0.287, 0.5, 0.75], [0.262, 0.5, 0.011], [0.112, 0.5, 0.0]]
        if FLUEGEL_MITTE:   # 376, 215 gilt für die alten Flügel, im Flügel Mitte bleibt der Wert der Eichung (Spalte Mitte aus der Datei)
            _im = next(i for i, f in enumerate(M.D["fluegel"]["Traditionelle"]) if f["name"] == "Mitte")
            for _p6 in ("Likud", "Shas"):
                _f6 = np.array(_xg["vg_fluegel"].get("Traditionelle", {}).get(_p6) or [], float)
                if _f6.ndim == 2 and _f6.shape[1] > _im:
                    _n6 = np.array(X["vg_fluegel"]["Traditionelle"][_p6], float)
                    _n6 = np.concatenate([_n6] + [_n6.min(1, keepdims=True)] * (_im + 1 - _n6.shape[1]), axis=1) if _n6.shape[1] <= _im else _n6
                    _n6[:, _im] = _f6[:, _im]; X["vg_fluegel"]["Traditionelle"][_p6] = _n6.tolist()
    for _m, _d in _xg.get("vg", {}).items():
        for _p, _v in _d.items():
            if (_m, _p) in PAARE: VG[PAARE.index((_m, _p))] = _v
for _m, _d in X.get("vg_fluegel", {}).items():
    for _p, _w in _d.items():
        _w = np.array(_w, float); _nf = len(M.D["fluegel"][_m])
        # 173, hat das Milieu mehr Flügel als die gespeicherte Bindung, bekommt ein neuer Flügel den kleinsten Wert der vorhandenen
        if _w.ndim == 2 and _w.shape[1] < _nf: _w = np.concatenate([_w] + [_w.min(1, keepdims=True)] * (_nf - _w.shape[1]), axis=1)
        fl_setzen(_m, _p, _w)
if SEK_ANTIKLERIKAL and "sek_anti_bindung_min" not in (os.environ.get("KT_AN") or "").split(","):
    # 314, der antiklerikale Flügel kommt aus dem Hauptflügel der Peripherie (kein Gegenflügel jenseits der Lagergrenze), seine Wähler
    # hatten dieselbe Wahlgeschichte. Er bekommt deshalb die Bindung des Hauptflügels, nicht den kleinsten Wert wie bei 173 (Ü)
    _fl5 = M.D["fluegel"]["Säkulare Peripherie"]
    _i5 = next((i for i, f in enumerate(_fl5) if f["name"] == "Antiklerikale Rechte"), None)
    _h5 = next((i for i, f in enumerate(_fl5) if "bereich" not in f), None)
    if _i5 is not None and _h5 is not None:
        for _m5, _p5 in list(PAARE):
            if _m5 != "Säkulare Peripherie": continue
            _w5 = fl_werte(_m5, _p5)
            if _w5.ndim == 2 and _w5.shape[1] > _i5: _w5 = _w5.copy(); _w5[:, _i5] = _w5[:, _h5]; fl_setzen(_m5, _p5, _w5)
if RAT_FLUEGEL_AN:
    # 161 (C 1) im nationalen Flügel ist die Bindung an die Parteien mit Rat halb so stark (S), er folgt dem Rat nicht
    for _p in ("UTJ", "Shas", "Yachad"):
        if ("Ultraorthodoxe", _p) in PAARE:
            _w = fl_werte("Ultraorthodoxe", _p)
            if _w.shape[1] == 2: _w = _w.copy(); _w[:, 1] *= 0.5; fl_setzen("Ultraorthodoxe", _p, _w)
if "bindung_alter" in (os.environ.get("KT_AN") or "").split(","):   # nur zum Vergleich, gilt nicht (Frage BK im Bericht v22)
    for _m, _p in list(PAARE):
        if _p in WAHLEN_VOR_2015: fl_setzen(_m, _p, fl_werte(_m, _p) * (1.0 - 0.75 ** WAHLEN_VOR_2015[_p]))
if _WN.AN:   # Berichtigung der Startdaten (Wahlmodell v7), diese Milieus hatten nie eine solche Bindung an Shas, die alte Sperre verdeckte sie
    for _m in ("Drusen", "Säkulare Peripherie"):
        if (_m, "Shas") in PAARE: fl_setzen(_m, "Shas", fl_werte(_m, "Shas") * 0.0)
ASC_START = {L: 0.0 for L in LN}   # von null aus geeicht (kleinster Wert, der 2015 trifft), nicht mehr vom alten Stand aus

ASC_AKTUELL = None   # Ausgangswerte der aktuellen Listen
ZUSATZ = None   # Nutzen je Gruppe und Partei aus der Laune, gesetzt vom Modul milieus
# Frage FH, Vorschlag hinter KT_AN=streit (S). Streit je Partei 0 bis 100 (politiker.streit_woche), kostet bei allen Wählern
# 0,3 mal Streit durch 100 in Einheiten der Nähe (Lehrer, Stöckle und Juhl 2024, Bericht v33, Punkt E c)
STREIT = {}; STREIT_AN = "streit" in (os.environ.get("KT_AN") or "").split(","); STREIT_K = 0.3

# v338 (Befund 106, Entscheidung vom 4. Dezember 2026) Wahl des Regierungschefs. Wähler stärken im eigenen Lager die Partei, die den
# Ministerpräsidenten stellen kann (strategisches Wählen, Cox 1997, Israel 2015). Chance auf das Amt hat jede Liste der letzten öffentlichen
# Umfrage, Sitze zum Quadrat durch die Summe der Quadrate (Ü). Jede Partei, die für eine Gruppe in Frage kommt, bekommt dort Beta mal
# ihre Chance. Gebunden an Lage und Position, nicht an eine Partei
import os as _os_beta
AMT_BETA = float(_os_beta.environ.get("KT_AMT_BETA", "1.0"))  # (S, KT_AMT_BETA nur für Messungen) Folgeauftrag zu v9: mit dem Bonus je Lager und nach Anteil neu gesetzt. Abgetastet 0,8 bis 3, die Summe der Quadrate der Ausgangswerte ist bei 2 am kleinsten (4,98), ab 1,1 fällt Meretz ohne Ausgangswert unter die Hürde (feste Prüfung), bei 1,0 3,31 %. Vorher 1,18, geeicht an den Nationalreligiösen 2015
AMT_BETA_START = AMT_BETA   # 374
AMT_KNAPP = [1.0]; AMT_KNAPP_START = [1.0]   # v338 (Befund 112) 4 mal a mal (1 minus a), a Anteil der Ersten an den Quadraten der beiden Stärksten
AMT_KAND = []    # [(Partei, Chance), ...] je Liste, die Partei an der Spitze der Liste
AMT_VORSPRUNG = "amt_vorsprung" in (os.environ.get("KT_AN") or "").split(",")   # Vorschlag FDP, Folgeauftrag zu v60
AMT_VORSPRUNG2 = "amt_vorsprung2" in (os.environ.get("KT_AN") or "").split(",")   # Vorschlag FDP, zweite Fassung
AMT_NUR_FUEHR = "amt_fuehrende" not in (os.environ.get("KT_AUS") or "").split(",")   # 370 (FCQ, Pascal 18. Dezember 2026, Standard, Messschalter KT_AUS=amt_fuehrende)
import os as _osw
WIRK_SD = float(_osw.environ.get("KT_WIRK_SD", "1.6"))   # Unsicherheit der Wähler an der Hürde in Punkten (S, Vorschlag vom 5. Dezember 2026,
# Entscheidung offen, vorher 1 Punkt). Wie bei den Parteien die Bewegung bis zur Wahl, nicht nur der Messfehler. Mit 1 Punkt kippt eine
# Partei bei 4 % von selbst auf 3,5 oder 4,3 %, Meretz scheiterte 2015 in 15 von 36 Läufen
AMT_ZWISCHEN = float(os.environ.get("KT_AMT_ZWISCHEN", "0.5"))   # Messwert KT_AMT_ZWISCHEN (Folgeauftrag 2 zu v29, 3d, Doc ohne 33 ist 0). (S, Vorschlag vom 5. Dezember 2026, Eintrag 33, eine Entscheidung von Pascal ist nicht belegt) zwischen den Wahlen gilt der Bonus für das Amt zur Hälfte, im Wahlkampf voll.
                     # Geeicht an den Umfragen 2016 bis 2018, Likud im Mittel etwa 26 Sitze bei 30 Sitzen in der Wahl 2015 (Ü)
AMT_AKTIV = [True]   # v338 (Befund 117, Entscheidung 4.12.) strategisch gewählt wird nur im Wahlkampf, vom Spielkern gesetzt
AMT_START = []
AMT_LAGER = {}   # nur Messung: Liste -> Lager ("A", "B") nach dem letzten Aufruf
AMT_LISTEN = {}  # Listen beim letzten Aufruf von amt_setzen
AMT_KOAL = []    # 203, Parteien der Regierung (zuerst die des Ministerpräsidenten), vom Spielkern gesetzt
AMT_KOORD = float(os.environ.get("KT_AMT_KOORD", "3"))   # (S) 2 ist die alte Regel
AMT_FERN = 0.5   # (S) eine Liste führt ein eigenes Lager, wenn ihr Verhältnis zur stärksten Liste unter der Hälfte von deren Verhältnis zu sich selbst liegt
# 206 (DH, Entscheidung von Pascal vom 8. Dezember 2026, 20:46 Uhr, Schwelle S). Ein Lager führt die Partei des amtierenden
# Ministerpräsidenten, das andere die stärkste Liste außerhalb seiner Koalition. Nur wo das nicht entscheidet (kein amtierender
# Ministerpräsident im Feld, keine Liste außerhalb der Koalition), führt die stärkste Liste das eine Lager und die stärkste, deren
# Positionen ihr fern stehen (Abstand ab 0,1, vorher 0,2), das andere. Gemessen v198 (Läufe 0 und 27). Lag Gantz vorn, stand der
# Likud bei 0,16 bis 0,19 und galt nicht als fern, das zweite Lager führte dann das Jüdische Heim oder die Partei Bennett.
# Gegenproben 2015 Likud gegen Union, 2019 Likud gegen Gantz, 2021 Likud gegen Lapid. Schalter KT_AUS=lager_zweiter (alte Regel, 0,2)
_ZWEITER = "lager_zweiter" not in (os.environ.get("KT_AUS") or "").split(",")
GROSSE_KOALITION = "lager_grosse_koalition" not in (os.environ.get("KT_AUS") or "").split(",")   # 345, Lager bei einer großen Koalition
LAGER_GK_ABSTAND = "lager_gk_abstand" in (os.environ.get("KT_AN") or "").split(",")   # 345, Wortlaut nach dem Abstand (Messschalter)
AMT_FUEHR = []; FUEHR_WAHL = []   # 345, Parteien an der Spitze der beiden Lager, zuletzt gerechnet und am Tag der letzten Knessetwahl
AMT_FERN_POL = 0.1 if _ZWEITER else 0.2   # (S) Abstand der Positionen, ab dem eine Liste der stärksten fern steht (2015 Union 0,61, Yesh Atid 0,31, Kulanu und Yisrael Beiteinu 0,16, Tkuma 0,10, Jüdisches Heim 0,03)
def _pol_abstand(p, q):
    """Abstand der Positionen zweier Parteien wie in der Verhandlung (abgeleitet.achsabstand). Fehlt eine Partei dort noch, das
    Mittel der quadrierten Abstände über die fünf Achsen ohne Gewichte."""
    import sys as _sys_w
    A_ = _sys_w.modules.get("abgeleitet")
    try:
        if A_ is not None and p in A_.POS and q in A_.POS: return A_.achsabstand(p, q)[0]
    except Exception: pass
    pp, pq = M.D["positionen"].get(p), M.D["positionen"].get(q)
    if not pp or not pq: return 0.0
    return sum(((pp[a] - pq[a]) / 100.0) ** 2 for a in "SNRWF") / 5.0
def _lager_mix():
    """Wählermischung je Liste nach Milieus aus der letzten Rechnung (Stimmen, nicht Anteile)."""
    R = getattr(M, "R", None)
    if R is None or R["share_L"].shape[1] != len(LN) or R["share_L"].shape[0] != len(GRUPPEN): return dict(_MIX_LETZT)   # letzte bekannte Mischung
    reg = M.D["regionen"]; out = {L: {} for L in LN}
    for g, (m, a) in enumerate(GRUPPEN):
        x = sum(r["wb"] * r["anteile"][m] for r in reg.values()) * M.D["anteile"][m].get(a, 0.0) * M.D["beteiligung"][m].get(a, 1.0)
        for l, L in enumerate(LN): out[L][m] = out[L].get(m, 0.0) + x * float(R["share_L"][g, l])
    for L in out:
        t = sum(out[L].values()); out[L] = {m: v / t for m, v in out[L].items()} if t > 0 else {}
    _MIX_LETZT.update({L: v for L, v in out.items() if v})
    return {L: (out.get(L) or _MIX_LETZT.get(L) or {}) for L in dict.fromkeys([*out, *_MIX_LETZT])}
_MIX_LETZT = {}
def _lager_p_setzen(listen):
    """361. Lager je Partei für die Lagerbindung (modell.LAGER_P), aus den Lagern der Listen bei der Wahl des Regierungschefs."""
    if not _modell.LAGERBINDUNG: return
    # -1 auf einer Liste ohne Lager (wie bei der Wahl des Regierungschefs), -2 auf keiner Liste (Lager nach den Positionen, siehe
    # _lager_nach_position, neue Parteien bekommen den Lageranteil so sofort)
    lp = np.full(len(PARTEIEN), -2, int)
    for L, ps in listen.items():
        for p in ps:
            if p in PARTEIEN: lp[PARTEIEN.index(p)] = -1
    for L, c in AMT_LAGER.items():
        for p in listen.get(L, []):
            if p in PARTEIEN: lp[PARTEIEN.index(p)] = 0 if c == "A" else 1
    _modell.LAGER_P[0] = lp; _modell.LAGER_ZUORDNEN[0] = _lager_nach_position; _LAGER_POS.clear()
    lf = np.zeros(len(PARTEIEN), bool)   # 365, Parteien der Listen, die ein Lager führen
    for L, ps in listen.items():
        if ps and ps[0] in AMT_FUEHR:
            for p in ps:
                if p in PARTEIEN: lf[PARTEIEN.index(p)] = True
    _modell.LAGER_F[0] = lf
# 362 (Folgeauftrag zu v48 Punkt 1, Entscheidung Pascal, Werte S, Schalter KT_AN=lager_sperre). Lager auch über die Koalitionssperre.
# Nach 203 (wer mit genau einem Führenden regiert) gehört, wer eine Koalitionssperre (Groll seines Chefs ab 60) gegen den Chef genau eines
# der beiden Führenden hat, zum anderen Lager, wer Sperren gegen beide hat, zu keinem. Sonst die Positionen (198). Vorbilder Sa'ar 2021,
# Gantz 2019, Lieberman ab 2019. Gilt beim Bonus für das Amt, beim Ereignis Listen (block3.pol_lager) und in der Regierungsbildung (vtest.lager_pol)
LAGER_SPERRE = "lager_sperre" in (os.environ.get("KT_AN") or "").split(",")
def koal_sperre(p, q):
    """362. Hat der Chef von p eine Koalitionssperre gegen den Chef von q (Groll ab 60, Doc Groll gegen Personen, Koalition)."""
    import sys as _sy
    A_ = _sy.modules.get("abgeleitet"); a, b = CHEF_AKTUELL.get(p), CHEF_AKTUELL.get(q)
    if A_ is None or not a or not b: return False
    _PE = _sy.modules.get("kern.personen")
    if _PE is not None and _PE.liberal_gegen(a[0], b[0]): return True   # 364 (Vorschlag FCH)
    return A_.D["GROLL"].get(f"{a[0]}|{b[0]}", 0.0) >= 60
_LAGER_POS = {}; CHEF_DA = set()   # 361, Lager nach Positionen je Partei bis zum nächsten Setzen, Parteien mit Chef beim letzten Stand
def _lager_nach_position(p):
    """361. Lager einer Partei, die auf keiner Liste steht, nach dem Abstand der Positionen zu den beiden Führenden (wie 198). Nur für
    Parteien, die es gibt (mit Chef, auch die Probepartei bei der Gründung), aufgelöste Parteien haben kein Lager. Klientelparteien und
    Parteien ohne zwei Führende haben keines."""
    if p in _LAGER_POS: return _LAGER_POS[p]
    if p in _mm.KLIENTEL or len(AMT_FUEHR) < 2 or (CHEF_DA and p not in CHEF_DA and p != "__probe__"): c = -1
    elif p in AMT_FUEHR: c = AMT_FUEHR.index(p)
    else:
        try: c = 0 if _pol_abstand(p, AMT_FUEHR[0]) <= _pol_abstand(p, AMT_FUEHR[1]) else 1
        except Exception: c = -1
    if p != "__probe__": _LAGER_POS[p] = c
    return c
# 375 (Vorschlag, Frage FCU, Folgeauftrag zu v53, Punkt 1, Schalter KT_AN=amt_abstimmung, Werte S). Die Stärke des Bonus für das Amt hängt
# davon ab, wie sehr die Wahl eine Abstimmung über den amtierenden Ministerpräsidenten ist. Maß ist der Anteil der Sitze (Wahlabsicht ohne
# Bonus, wie bei den Führenden) der übrigen jüdischen Listen, deren Spitze eine Koalitionssperre gegen ihn hat (koal_sperre, Groll ab 60,
# mit 364 auch liberal gegen einen Angeklagten). Die Liste des Ministerpräsidenten zählt nicht mit, die arabischen Listen (Zielmilieu nur
# Arabische Bürger) auch nicht, sie regieren mit keinem jüdischen Ministerpräsidenten, ihre Haltung sagt nichts über die Abstimmung über ihn.
# Klientelparteien zählen wie alle, sperren sie nicht, senken sie den Anteil. Bis AMT_REF_UNTEN gilt AMT_BETA (1,0), ab AMT_REF_OBEN
# AMT_REF_MAX (2,67), dazwischen gerade. Echt 2015 Meretz 5 von 77 Sitzen (6 %), April 2019 Blau-Weiß, Arbeitspartei, Meretz 45 von 75
# (60 %), September 2019 mit Yisrael Beiteinu 52 von 75 (69 %), 2020 47 von 69 (68 %)
AMT_REF = "amt_abstimmung" in (os.environ.get("KT_AN") or "").split(",")
AMT_REF_UNTEN = float(os.environ.get("KT_AMT_REF_UNTEN") or 0.2); AMT_REF_OBEN = float(os.environ.get("KT_AMT_REF_OBEN") or 0.6)
AMT_REF_MAX = float(os.environ.get("KT_AMT_REF_MAX") or 2.67)
AMT_REF_STAND = {}   # letzter Stand, Anteil, Stärke, sperrende Listen (nur Messung)
def amt_abstimmung(sitze, listen):
    """375. Stärke des Bonus für das Amt aus dem Anteil der sperrenden Sitze, setzt AMT_BETA."""
    global AMT_BETA
    kol = list(AMT_KOAL); mp = kol[0] if kol else "Likud"
    L_mp = next((L for L in sitze if mp in (listen.get(L) or [L])), None)
    num = den = 0.0; sperr = []
    for L, k in sitze.items():
        ps = listen.get(L) or [L]
        if L == L_mp or not ps or k <= 0: continue
        if all(_mm.ZIELMILIEUS.get(q) == ["Arabische Bürger"] for q in ps): continue
        den += k
        if any(koal_sperre(q, mp) for q in ps): num += k; sperr.append(L)
    a = num / den if den > 0 else 0.0
    t = min(1.0, max(0.0, (a - AMT_REF_UNTEN) / max(1e-9, AMT_REF_OBEN - AMT_REF_UNTEN)))
    AMT_BETA = AMT_BETA_START + (AMT_REF_MAX - AMT_BETA_START) * t
    AMT_REF_STAND.clear(); AMT_REF_STAND.update(anteil=round(a, 3), beta=round(AMT_BETA, 3), sperren=sperr, mp=mp)
def amt_setzen(sitze, listen=None):
    """Chance auf das Amt je Liste. Folgeauftrag zu v9, Punkt 7 (freigegeben von Pascal): der Bonus geht an die beiden Lager, die den
    Ministerpräsidenten stellen können. Lager A sammelt sich um die stärkste Liste, Lager B um die stärkste Liste, die ihr fern
    steht (Verhältnis der Wählermischungen zur stärksten Liste unter der Hälfte ihres Verhältnisses zu sich selbst, S). Jede andere
    Liste gehört zu dem der beiden, dem ihre Wähler näher stehen, wenn das Verhältnis dorthin nicht negativ ist. Listen, deren Wähler
    zu beiden ein negatives Verhältnis haben (2015 die Vereinte Liste), und Klientelparteien (Shas, UTJ) bekommen keinen Bonus, sie
    stellen keinen Ministerpräsidenten. Innerhalb eines Lagers ist die Chance Sitze hoch AMT_KOORD (176, 3) durch die Summe im Lager
    (kein harter Wechsel zwischen zwei fast gleich starken Listen), halb nach Eignung (147). Die Knappheit gilt zwischen den Kandidaten
    der Lager (342), 4 mal a mal (1 minus a), a ist der Anteil der stärksten Liste von Lager A an den Quadraten der Sitze der beiden
    Kandidaten. KT_AUS=amt_lager rechnet wie vorher."""
    listen = listen or LISTEN
    if AMT_REF: amt_abstimmung(sitze, listen)   # 375
    _WN.SITZE.clear(); _WN.SITZE.update({L: float(k) for L, k in sitze.items()})
    AMT_LISTEN.clear(); AMT_LISTEN.update({L: list(ps) for L, ps in listen.items()})   # nur gemerkt, für die Schätzung der Parteien (Frage DE)
    top = [(k, L) for L, k in sitze.items() if L in listen and listen[L] and k > 0]
    q = sum(k * k for k, L in top)
    if not q: AMT_KAND[:] = []; return
    mix = _lager_mix() if "amt_lager" not in _os_aus() else {}
    wahl = [(k, L) for k, L in top if listen[L][0] not in _mm.KLIENTEL and mix.get(L)]
    roh = {L: k for k, L in wahl}; _WN.EIGNUNG.clear()
    if _WN.AN and _WN.WERT["eignung"]:
        # 284 (Pascal, 31. Dezember 2026) Das Milieu sucht sich seinen Kandidaten, Herzog, Lapid, Gantz, Eisenkot. Gezählt wird Stärke der Partei
        # mal Eignung ihres besten Mannes. Liegt eine Partei klar vorn, führt sie das Lager. Sind alle ähnlich stark oder alle schwach,
        # entscheidet, wem man das Amt zutraut. Vorher nur nach Sitzen, bei vier kleinen Parteien der Mitte gab es keinen Herausforderer
        _WN.EIGNUNG.update({L: _WN.eignung(listen[L]) for k, L in wahl}); wahl = [(k * _WN.EIGNUNG[L], L) for k, L in wahl]
    def lw(a, b): return sum(mix[a].get(m, 0.0) * mix[b].get(n, 0.0) * (2.0 if m == n else _mm.REL_MIL.get(m, {}).get(n, 0.0)) for m in mix[a] for n in mix[b])   # zum eigenen Milieu 2 wie in der Verhandlung
    AMT_LAGER.clear(); _modell.LAGER_P[0] = None   # 361
    if len(wahl) >= 2 and _mm.REL_MIL:
        L1 = max(wahl)[1]
        # fern ist eine Liste, deren Verhältnis zur stärksten unter der Hälfte von deren Verhältnis zu sich selbst liegt. Gemessen am
        # eigenen Verhältnis der zweiten Liste kippte die Einteilung im Wahlkampf 2015 von Woche zu Woche (ihre Wählermischung ändert
        # sich mit dem Bonus selbst), dann galt die Vereinte Liste als zweites Lager und der Bonus fiel für alle fast weg. Ein Lager
        # führen kann außerdem nur eine Liste, zu der wenigstens eine andere Liste kein negatives Verhältnis hat
        eigen1 = lw(L1, L1)
        # 198 (Entscheidung von Pascal vom 8. Dezember 2026, 17:00 Uhr, Schwelle S). Lager sind politisch, nicht soziologisch. Das
        # zweite Lager führt die stärkste Liste, deren Positionen der stärksten fern stehen (Abstand der Positionen ab AMT_FERN_POL),
        # jede andere Liste gehört zu dem Führenden, dem ihre Positionen näher stehen. Abstand wie in der Verhandlung (achsabstand,
        # nach den Achsgewichten beider Parteien), gemessen an der Partei an der Spitze der Liste. Die Ausnahme bleibt, Listen, deren
        # Wähler zu beiden Führenden ein negatives Verhältnis haben, gehören zu keinem Lager, und führen kann nur eine Liste, zu der
        # wenigstens eine andere kein negatives Verhältnis hat. Vorher nach der Wählermischung, 2019 stand so die Arbeitspartei im
        # Lager des Likud (38 % traditionelle Wähler). Schalter KT_AUS=lager_politisch
        _pol = "lager_politisch" not in _os_aus()
        def pa(a, b): return _pol_abstand(listen[a][0], listen[b][0])
        _kol = list(AMT_KOAL) if (_pol and _ZWEITER and "lager_regierung" not in _os_aus()) else []
        _ko1 = set(_kol); fern = []
        _Lmp = next((L for k, L in wahl if _kol and _kol[0] in listen[L]), None)   # 206, Liste des amtierenden Ministerpräsidenten
        if _Lmp is not None:
            # 345 (Nachtrag 2 zu Folgeauftrag zu v44, Punkt 2, Entscheidung von Pascal vom 16. Dezember 2026). Große Koalition. Regiert
            # der Ministerpräsident mit einer Partei, deren Positionen ihm fern stehen (ab AMT_FERN_POL wie in 206), führt die stärkste
            # solche Partei das andere Lager, auch in seiner Koalition (Gantz 2020). Sonst 206 wie bisher. Schalter KT_AUS=lager_grosse_koalition
            # Nach dem Wortlaut (Abstand ab 0,1) führte schon 2015 Kulanu (0,16 vom Likud) das andere Lager, deshalb gilt als große
            # Koalition, dass beide Führenden der letzten Knessetwahl in der Koalition sitzen, dann führt der Führende des anderen Lagers
            # dieses weiter. Wortlaut als Messschalter KT_AN=lager_gk_abstand
            fern = []
            if GROSSE_KOALITION and LAGER_GK_ABSTAND:
                fern = [(k, L) for k, L in wahl if L != _Lmp and listen[L][0] in _ko1 and pa(L, _Lmp) >= AMT_FERN_POL and any(M_ != L and lw(M_, L) >= 0 for _, M_ in wahl)]
            elif GROSSE_KOALITION and len(FUEHR_WAHL) == 2 and all(x in _ko1 for x in FUEHR_WAHL) and _kol[0] in FUEHR_WAHL:
                _anderer = next(x for x in FUEHR_WAHL if x != _kol[0])
                fern = [(k, L) for k, L in wahl if L != _Lmp and _anderer in listen[L]]
            if not fern: fern = [(k, L) for k, L in wahl if L != _Lmp and listen[L][0] not in _ko1 and any(M_ != L and lw(M_, L) >= 0 for _, M_ in wahl)]
            if fern: L1 = _Lmp; eigen1 = lw(L1, L1)
        if fern: pass
        elif _pol: fern = [(k, L) for k, L in wahl if L != L1 and pa(L, L1) >= AMT_FERN_POL and any(M_ != L and lw(M_, L) >= 0 for _, M_ in wahl)]
        else: fern = [(k, L) for k, L in wahl if L != L1 and lw(L, L1) < AMT_FERN * eigen1 and any(M_ != L and lw(M_, L) >= 0 for _, M_ in wahl)]
        if fern:
            L2 = max(fern)[1]; lager = {L1: "A", L2: "B"}; AMT_FUEHR[:] = [listen[L1][0], listen[L2][0]]
            for k, L in wahl:
                if L in lager: continue
                a, b = lw(L, L1), lw(L, L2)
                if max(a, b) < 0: continue
                # 203 (Zusatz zu 198, Entscheidung von Pascal vom 8. Dezember 2026, 19:56 Uhr). Eine Partei, die mit genau einem
                # der beiden Führenden regiert, gehört zu dessen Lager (Kulanu 2019 bei Netanyahu). Regiert sie mit beiden oder
                # mit keinem, entscheiden die Positionen (Arbeitspartei 2020). Schalter KT_AUS=lager_regierung
                _ko = set(AMT_KOAL) if "lager_regierung" not in _os_aus() else set()
                _r1, _r2 = listen[L1][0] in _ko, listen[L2][0] in _ko
                if _pol and listen[L][0] in _ko and _r1 != _r2: lager[L] = "A" if _r1 else "B"
                elif _pol and LAGER_SPERRE and (koal_sperre(listen[L][0], listen[L1][0]) or koal_sperre(listen[L][0], listen[L2][0])):
                    _g1, _g2 = koal_sperre(listen[L][0], listen[L1][0]), koal_sperre(listen[L][0], listen[L2][0])   # 362
                    if _g1 and _g2: continue
                    lager[L] = "B" if _g1 else "A"
                elif _pol: lager[L] = "A" if pa(L, L1) <= pa(L, L2) else "B"
                else: lager[L] = "A" if a >= b else "B"
            sq = {"A": 0.0, "B": 0.0}; ss = {"A": 0.0, "B": 0.0}
            for k, L in wahl:
                if L in lager: sq[lager[L]] += k ** AMT_KOORD; ss[lager[L]] += k
            # 176 (von Pascal entschieden am 8. Dezember 2026, Stärke S). Koordination im Lager. Der Effekt des Herausforderers geht
            # überproportional an die führende Liste des eigenen Lagers, Sitze hoch AMT_KOORD statt zum Quadrat. Gilt für beide Lager
            ch = {L: k ** AMT_KOORD / sq[lager[L]] for k, L in wahl if L in lager}
            # 370 (Vorschlag, Frage FCP, Folgeauftrag zu v50, Punkt 2, Schalter KT_AN=amt_fuehrende). Kandidaten für das Amt sind die beiden
            # Führenden der Lager (206), nur sie bekommen den Bonus, jede mit Chance 1 mal Knappheit. Wähler einer anderen Liste des Lagers
            # wissen, dass ihre Partei den Ministerpräsidenten nicht stellt (Arbeitspartei 2019 neben Gantz)
            if AMT_NUR_FUEHR: ch = {L: (1.0 if L in (L1, L2) else 0.0) for k, L in wahl if L in lager}
            # Vorschlag zu Frage FDP (Folgeauftrag zu v60, Punkt 1, Schalter KT_AN=amt_vorsprung, nicht im Standard). Der Führende eines
            # Lagers bekommt seine Chance mal seinem Vorsprung vor der zweitstärksten Liste desselben Lagers, (k1 hoch 3 minus k2 hoch 3)
            # durch (k1 hoch 3 plus k2 hoch 3), Hochzahl wie in 176. Bei Gleichstand weiß niemand, wer das Lager führt, der Bonus ist 0
            # und wächst mit dem Vorsprung. So springt nichts, wenn zwei Listen im Lager den Platz tauschen (Doc, Wahl des
            # Regierungschefs). Vorher sprang Gantz in der Woche, in der er die Arbeitspartei überholte, von 7 auf 24 %
            # Zweite Fassung (Schalter KT_AN=amt_vorsprung2). Der Bonus wächst nur beim Wechsel der Führung, von 0 bei Gleichstand bis
            # zum vollen Bonus, sobald der Führende ein Viertel mehr Sitze hat als die zweite Liste seines Lagers (S). Weit vorn bleibt
            # alles wie in 370, die Startwahl ist nicht berührt (Likud 30 gegen 10, Zionistische Union 24 gegen 11). Die erste Fassung
            # schwächte auch den Likud und Blau-Weiß fern vom Wechsel (gemessen v794, Likud 2020 26, Blau-Weiß 23)
            if AMT_NUR_FUEHR and AMT_VORSPRUNG2:
                for Lf in (L1, L2):
                    k1 = next(k for k, L in wahl if L == Lf); k2 = max((k for k, L in wahl if L != Lf and lager.get(L) == lager[Lf]), default=0.0)
                    if k2 > 0: ch[Lf] = min(1.0, max(0.0, (k1 / k2 - 1.0) / 0.25))
            if AMT_NUR_FUEHR and AMT_VORSPRUNG:
                for Lf in (L1, L2):
                    k1 = next(k for k, L in wahl if L == Lf); k2 = max((k for k, L in wahl if L != Lf and lager.get(L) == lager[Lf]), default=0.0)
                    ch[Lf] = (k1 ** AMT_KOORD - k2 ** AMT_KOORD) / max(1e-9, k1 ** AMT_KOORD + k2 ** AMT_KOORD)
            # 351 (Entscheidung von Pascal vom 16. Dezember 2026). 147 entfällt, die Aussicht im Lager richtet sich nur nach den Sitzen
            AMT_KAND[:] = sorted(((listen[L][0], c) for L, c in ch.items()), key=lambda x: -x[1])
            a_ = ss["A"] ** 2 / (ss["A"] ** 2 + ss["B"] ** 2)
            # 342 (Nachtrag 1 zu Folgeauftrag zu v44, Punkt 1 b, Entscheidung Pascal, Berichtigung nach dem Doc). Die Knappheit gilt
            # zwischen den Kandidaten der Lager, der stärksten Liste je Lager, nicht zwischen den Lagern als Summe. Messschalter
            # KT_AUS=amt_knapp_kandidat (Summe der Lager wie vorher)
            if _WN.AN and _WN.WERT["eignung"]:   # 284 eng ist das Rennen, wenn die Lager nah beieinander liegen, sonst gäbe es ohne Zweikampf keinen Sog und ohne Sog keinen Zweikampf
                sA, sB = (sum(k for L, k in roh.items() if lager.get(L) == c) for c in "AB")
                a_ = sA ** 2 / max(1e-9, sA ** 2 + sB ** 2)
            elif "amt_knapp_kandidat" not in _os_aus():
                kA = max((k for k, L in wahl if lager.get(L) == "A"), default=0.0); kB = max((k for k, L in wahl if lager.get(L) == "B"), default=0.0)
                if kA + kB > 0: a_ = kA ** 2 / (kA ** 2 + kB ** 2)
            AMT_KNAPP[0] = 1.0 if "knapp" in _os_aus() else 4.0 * a_ * (1.0 - a_)
            AMT_LAGER.update(lager); _lager_p_setzen(listen); return
    ch = {L: k * k / q for k, L in top}   # 351, ohne Eignung (147 entfällt)
    AMT_KAND[:] = sorted(((listen[L][0], c) for L, c in ch.items()), key=lambda x: -x[1])
    zwei = sorted((k for k, L in top), reverse=True)[:2]
    a_ = zwei[0] ** 2 / (zwei[0] ** 2 + zwei[1] ** 2) if len(zwei) == 2 else 1.0
    AMT_KNAPP[0] = 1.0 if "knapp" in _os_aus() else 4.0 * a_ * (1.0 - a_)
RETT = {}   # Partei -> Chance zu scheitern mal (1 minus Chance zu scheitern), vom Spielkern mit dem Abzug gesetzt
RETT_K = float(_osw.environ.get("KT_RETT_K", "1.2"))   # (S, geeicht, Entscheidung offen)
def rett_matrix():
    """Rettung an der Hürde (Vorschlag vom 5. Dezember 2026). Wähler, für die die Partei in Frage kommt (Vorauswahl, Verhältnis zum
    Milieu mindestens 0, wie beim Bonus für das Amt), geben ihr k mal Chance zu scheitern mal (1 minus Chance zu scheitern). Am größten
    bei 50 %, klein bei sicher drin oder hoffnungslos. Der Abzug (0,4 mal Chance zu scheitern, bei allen Wählern) bleibt."""
    Z = np.zeros((len(GRUPPEN), len(PARTEIEN)))
    for p, r in RETT.items():
        if p not in PARTEIEN or not r: continue
        j = PARTEIEN.index(p)
        geht = (V["rel"][:, j] >= 0) & V["ok_any"][:, j]
        Z[:, j] = np.where(geht, RETT_K * r, 0.0)
    return Z

# 359 (FCD, Folgeauftrag zu v47, Pascal 17. Dezember 2026). Gewicht des Bonus für das Amt bei Prinzipientreuen und Kompromisslosen je 0,25
# (vorher wie bei den Kandidaten 0,5 und 0,25). Pragmatische 1. Gilt nur für den Bonus für das Amt, die Gewichte der Kandidaten bleiben.
# KT_AMT_PRINZ und KT_AMT_KOMPR nur zum Messen (Frage DD)
AMT_PRINZ_STD, AMT_KOMPR_STD = 0.25, 0.25
_AMT_CW = np.array([{"prag": P["cw_prag"], "prinz": float(os.environ.get("KT_AMT_PRINZ") or AMT_PRINZ_STD), "kompr": float(os.environ.get("KT_AMT_KOMPR") or AMT_KOMPR_STD)}[a] for (m, a) in GRUPPEN])
# Frage ED (Folgeauftrag 2 zu v25, Punkt 3, Themenhoheit bei Sicherheit, Vorschlag, Standard aus, an mit KT_AN=themenhoheit, Werte S).
# Je größer die Bedrohung und je stärker ein Milieu Sicherheit gewichtet, desto mehr zählt dort die Frage, wer das Land führen soll.
# Der Bonus für das Amt wächst je Gruppe um TH_K mal Bedrohung mal Gewicht der Sicherheit im Milieu durch 30. Bedrohung ist die
# Sicherheitslage im Mittel der Regionen über dem Stand 2015 (33,7), auf 0 bis 1 gestreckt (bei 100 ist sie 1). Ohne Bedrohung kein
# Gewinn. Kein Wert je Partei, es gewinnt, wem das Lager das Amt zutraut (Petrocik 1996 Themenhoheit, für Israel Berrebi und Klor
# 2008, Getmansky und Zeitzoff 2014, Terror und Raketen verschieben Stimmen nach rechts)
THEMENHOHEIT = "themenhoheit" in (os.environ.get("KT_AN") or "").split(",")
TH_K = float(os.environ.get("KT_TH_K", "1.0")); TH_RUHE = 33.7
def _th_faktor():
    import sys as _sy
    PE = _sy.modules.get("kern.personen"); s = PE._SPIEL[0] if PE and getattr(PE, "_SPIEL", None) else None
    lage = getattr(s, "lage", None) if s is not None else None
    if not lage: return np.ones(len(GRUPPEN))
    b = max(0.0, min(1.0, (sum(lage.values()) / len(lage) - TH_RUHE) / (100.0 - TH_RUHE)))
    return np.array([1.0 + TH_K * b * M.D["gewichte"][m].get("S", 0.0) / 30.0 for (m, a) in GRUPPEN])
# 293 (R3, Folgeauftrag zu v34, Regel von Pascal, Lücke im Doc „Pragmatisch, belohnt Regierungsbeteiligung“, Stärke S). Pragmatische
# Wähler bekommen für jede Partei, die für sie in Frage kommt, REG_BETA mal die erwartete Chance der Partei, nach der Wahl zu regieren
# oder zu tolerieren (regierung.chance_regieren, aus der Sondierung mit den Sitzen der Umfrage). Prinzipientreue und Kompromisslose
# bekommen nichts. Wirkt wie der Bonus für das Amt im Wahlkampf voll, dazwischen mit AMT_ZWISCHEN. Quelle Bargsted und Kedar 2009
# (Coalition-Targeted Duvergerian Voting, Israel 2006). Schalter KT_AUS=reg_chance, Stärke KT_REG_BETA nur zum Messen
REG_CHANCE = {}; REG_START = {}
REG_BETA = float(os.environ.get("KT_REG_BETA", "0.2"))   # 0,2, die feste Prüfung test_richtung hält bis 0,2 (bei 0,25 Umkehrung bei den Kahanisten, Tkuma pragmatisch unter kompromisslos)
REG_AN = "reg_chance" in (os.environ.get("KT_AN") or "").split(",")   # Standard aus bis Frage FAJ (Bericht v35, Dauer), an mit KT_AN=reg_chance
def reg_matrix():
    Z = np.zeros((len(GRUPPEN), len(PARTEIEN)))
    if not REG_CHANCE or REG_BETA == 0: return Z
    prag = np.array([1.0 if a == "prag" else 0.0 for (m, a) in GRUPPEN])
    for j, p in enumerate(PARTEIEN):
        c = REG_CHANCE.get(p, 0.0)
        if c <= 0: continue
        geht = (V["rel"][:, j] >= 0) & V["ok_any"][:, j]
        Z[:, j] = np.where(geht, REG_BETA * c * prag, 0.0)
    return Z

def amt_matrix():
    # v338 (Entscheidung 4.12.) jede Partei, die für die Gruppe in Frage kommt (Vorauswahl, Verhältnis zum Milieu mindestens 0), bekommt
    # Beta mal ihre Chance auf das Amt. Die stärkste zieht so am meisten, ohne Sprung, wenn zwei Bewerber den Platz tauschen
    Z = np.zeros((len(GRUPPEN), len(PARTEIEN)))
    if not AMT_KAND or AMT_BETA == 0: return Z
    for p, c in AMT_KAND:
        if p not in PARTEIEN: continue
        j = PARTEIEN.index(p)
        geht = (V["rel"][:, j] >= 0) & V["ok_any"][:, j]
        Z[:, j] = np.where(geht, AMT_BETA * AMT_KNAPP[0] * c, 0.0)   # v338 (Befund 112, Entscheidung 4.12.) mal Knappheit des Rennens
        if THEMENHOHEIT: Z[:, j] = Z[:, j] * _th_faktor()
        # Folgeauftrag zu v9 (Entscheidung offen). Strategisch wählen vor allem die Pragmatischen. Der Bonus zählt je Anteil mit
        # demselben Gewicht wie der Kandidat (pragmatisch 1, prinzipientreu 0,5, kompromisslos 0,25). Nach dem Doc (Pragmatisch,
        # prinzipientreu und kompromisslos) wechseln Kompromisslose nie Richtung Mitte, mit dem vollen Bonus mal Streuung 3 wählten
        # die kompromisslosen Linken 2015 zu 65 % die Arbeitspartei und Meretz hing am Ausgangswert
        if "amt_anteil" not in _os_aus(): Z[:, j] = Z[:, j] * (_AMT_CW if _AMT_CW is not None else cwv)
    # Vorschlag zu Punkt 1 (Folgeauftrag zu v58, Frage FDM, Schalter KT_AN=rat_bonus, nicht im Standard). Wer eine Partei mit Rat
    # wählt (Shas, UTJ, Yachad mit Rabbiner), folgt dem Rat und wählt nicht strategisch. Die Partei mit Rat bekommt in jeder Gruppe, in der
    # sie in Frage kommt, denselben Bonus wie der stärkste Bewerber dort, der Bonus zieht ihre Wähler also nicht weg. Vorbild Shas und
    # UTJ 2019, beide wuchsen im Duell Netanyahu gegen Gantz
    if RAT_BONUS:
        zmax = Z.max(axis=1)
        for r in RAT:
            if r not in PARTEIEN: continue
            j = PARTEIEN.index(r); geht = (V["rel"][:, j] >= 0) & V["ok_any"][:, j]
            Z[:, j] = np.where(geht, np.maximum(Z[:, j], zmax), Z[:, j])
    return Z
RAT_BONUS = "rat_bonus" in (os.environ.get("KT_AN") or "").split(",")
# 396 (Vorschlag zu Frage FDM, Variante ohne Überschuss, Schalter KT_AN=rat_treu, nicht im Standard). Wer ohne den Bonus für das Amt eine
# Partei mit Rat wählen würde (Shas, UTJ, Yachad mit Rabbiner), folgt dem Rat, für ihn gilt der Bonus nicht. Die Partei mit Rat bekommt
# keinen eigenen Bonus. Gerechnet je Stützstelle in modell.gleichgewicht
RAT_TREU = "rat_treu" in (os.environ.get("KT_AN") or "").split(",")


def anteile_start():
    """Stimmenanteile mit den Listen und Ausgangswerten des Starts 2015 (Wert je Liste plus Versatz je Partner), für die Eichung."""
    alt = dict(ASC_VERSATZ)
    try:
        ASC_VERSATZ.clear(); ASC_VERSATZ.update(START_VERSATZ)
        return anteile_land(asc=ASC_START)
    finally:
        ASC_VERSATZ.clear(); ASC_VERSATZ.update(alt)

def anteile_land(asc=None, vg=None):
    """Stimmenanteile je Liste (Summe 1, ohne andere Listen) für das ganze Land."""
    a = (ASC_AKTUELL or ASC_START) if asc is None else asc
    setze(globals()["VG"] if vg is None else vg, np.array([a[L] for L in LN]))
    st, bet, mil = M.land()
    return dict(zip(LN, anteile(st))), bet

# ---- Listen frei setzen (Konzept v322, Ausgangswert bei geteilten und neuen Listen) ----
import math as _math
from . import modell as _mm
_START_LISTEN = {L: list(ps) for L, ps in LISTEN.items()}
SCHLUESSEL = {"Awoda": 19, "Hatnua": 5, "Hadash": 5, "Ra'am": 3, "Balad": 3, "Ta'al": 2, "Jüdisches Heim": 6, "Tkuma": 2, "Yachad": 3, "Otzma": 1}
# v338 (Entscheidung vom 4. Dezember 2026, L) Wähleranteil der Partner einer Liste von 2015 aus dem letzten getrennten Antritt. Der
# Listenschlüssel war eine Verhandlung über Plätze und kein Maß für Wähler. Zionistische Union 2013 (Awoda 11,39, Hatnua 4,99),
# Vereinte Liste 2013 (Hadash 2,99, Ra'am und Ta'al 3,65 nach Schlüssel 3 zu 2, Balad 2,56), Jüdisches Heim 2009 (Mafdal 2,87,
# Nationale Union 3,34, davon Tkuma etwa 80 %), Yachad 2015 (Otzma LeYisrael 2013 1,76 vom Gesamt 2,97)
WAEHLER_ANTEIL = {"Awoda": 11.39, "Hatnua": 4.99, "Hadash": 2.99, "Ra'am": 2.19, "Ta'al": 1.46, "Balad": 2.56, "Jüdisches Heim": 2.87,
                  "Tkuma": 2.65, "Otzma": 1.76, "Yachad": 1.21}   # Tkuma etwa 80 % der Nationalen Union 2009 (S), Moledet und Hatikva gingen später eigene Wege
START_VERSATZ = {}   # v338 (L) geeichter Versatz je Partner einer Liste von 2015, gibt jedem seinen Wähleranteil
def _partei_asc():
    """Ausgangswert je Partei: Liste plus geeichter Versatz (L), vor der Eichung ln(Wähleranteil), allein der Wert der Liste."""
    out = {}
    for L, ps in _START_LISTEN.items():
        tot = sum(WAEHLER_ANTEIL.get(p, 1) for p in ps)
        for p in ps: out[p] = ASC_START[L] + (START_VERSATZ.get(p, _math.log(WAEHLER_ANTEIL.get(p, 1) / tot)) if len(ps) > 1 else 0.0)
    return out
PARTEI_ASC = _partei_asc()
_MIL_KURZ = {"Zentrum": "Säkulares Zentrum", "Peripherie": "Säkulare Peripherie"}
_CHEFS = {}
for _p in json.load(open(os.path.join(_DATEN, "personen2015.json"), encoding="utf-8")):
    if "Chef" in _p[2] or "Oppositionsführer" in _p[2]:
        _CHEFS[{"Otzma Yehudit": "Otzma"}.get(_p[0], _p[0])] = (_p[1], _p[7], _mm.ANSEHEN_EIGNUNG.get(_p[1], _p[8]), _MIL_KURZ.get(_p[3].split(",")[0], _p[3].split(",")[0]))   # 344

ASC_VERSATZ = {}; ASC_ZIEL = {}; WIRK = {}; WAHLKAMPF = {}
AUS_UEBERALL = "aus_ueberall" not in (os.environ.get("KT_AUS") or "").split(",")   # Folgeauftrag zu v60, Punkt 3, seit 1.2 Standard (221), eine Partei, die es nicht gibt oder die nicht antritt, wählt niemand
AUS_PARTEIEN = set()   # aufgelöst (dauerhaft) oder Verzicht auf die nächste Wahl, gesetzt von kern.buendnis
def _rel_setzen():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "daten", "daten.json")))
    _mm.REL_MIL.update(d["REL"])
    if "fbe_327" in _os_aus() and "Russischsprachige" in _mm.REL_MIL:   # Messschalter, Stand vor 327 (fehlte hier bis v44, Kandidaten)
        _mm.REL_MIL["Russischsprachige"]["Säkulare Peripherie"] = _mm.REL_MIL["Säkulare Peripherie"]["Russischsprachige"] = 0.0
    # Ausgangswerte so nachziehen, dass die Wahl 2015 gleich bleibt (die Kandidatenwerte stecken in der Kalibrierung)
    global V
    # v338 (Entscheidung vom 4. Dezember 2026) Ziel sind die echten Stimmen 2015 je Liste, nicht der letzte Stand des Modells. Sonst
    # bliebe jeder Umbau der Listen (Yachad mit Otzma) in der Eichung stecken
    _t = sum(_mm.ECHT_STIMMEN[L] for L in LN); ziel = {L: _mm.ECHT_STIMMEN[L] / _t for L in LN}
    P["bel_rel"] = 10.0   # v337 (56) Beliebtheit je Milieu, 10 je Stufe (S)
    V = vorb(P)
    for _ in range(8):
        eich_schritt(ziel, lambda: anteile_land(asc=ASC_START))
    _chef_statt_start(); V = vorb(P); _nischen_faktor(); _partner_binden(); _partner_eichen(ziel, runden=0)
    for _ in range(40):
        if eich_schritt(ziel, lambda: anteile_land(asc=ASC_START)) <= EICH_TOLERANZ: break
    PARTEI_ASC.clear(); PARTEI_ASC.update(_partei_asc()); ASC_NEU.clear(); ASC_NEU.update(PARTEI_ASC)

ASC_NEU = {}   # Ausgangswerte zum Start im neuen Modell, für Spielstände von vor 1.2
EICH_TOLERANZ = 0.0005   # (S) 0,05 Punkte der Stimmen
def eich_schritt(ziel, rechne=None):
    """Ein Schritt der Eichung des Ausgangswerts je Liste auf die Stimmen von 2015. Eine Liste, die schon auf 0,05 Punkte genau liegt,
    bleibt, wie sie ist. Ohne diese Toleranz lief der Wert von Listen, die kaum auf ihn reagieren (Vereinte Liste, UTJ), mit jedem
    Schritt weiter weg (+1,4 und −1,6), ohne dass sich ihr Ergebnis änderte. Solche Werte wirken später trotzdem, bei den wenigen
    Wählern, die reagieren, und wenn sich Listen teilen. Gibt die größte Abweichung zurück."""
    jetzt, _ = (rechne or anteile_start)()
    gr = 0.0
    for L in LN:
        d = float(ziel[L]) - float(jetzt[L]); gr = max(gr, abs(d))
        if abs(d) > EICH_TOLERANZ: ASC_START[L] += (0.6 / _WN.WERT["laune"] if _WN.AN else 0.7) * _math.log(max(float(ziel[L]), 1e-9) / max(float(jetzt[L]), 1e-9))
    return gr

def _chef_statt_start():
    """v338 (Entscheidung vom 4. Dezember 2026) die Eichung rechnet wie das Spiel. Auf den Listen von 2015 wirkt für jeden Partner außer
    dem Kopf sein eigener Chef als Kandidat (wie in setze_listen). Vorher fehlte das in der Eichung, im Spiel zog Uri Ariel Tkuma um 0,67 herunter"""
    for L, ps in _START_LISTEN.items():
        if len(ps) < 2: continue
        kopf = max(ps, key=lambda p: (SCHLUESSEL.get(p, 0), PARTEI_ASC.get(p, 0.0)))
        for p in ps:
            if p != kopf and p in _CHEFS: _mm.CHEF_STATT[p] = _CHEFS[p]

PARTNER_EIGEN = _WN.AN and "partner_eigen" not in (os.environ.get("KT_AUS") or "").split(",")
# 166 (Beschreibung von Pascal, 31. Dezember 2026, Zahlen S) Vier arabische Parteien, vier Nischen. Ra'am hat die Religiösen und die Pragmatischen, die
# mitregieren wollen, Hadash als alte große Partei die meiste Identifikation, Balad die Kompromisslosen, Ta'al lebt von Tibi und seinen Fans.
# Je Flügel (Hauptströmung, Integrationsorientierte, Islamisch-Konservative, Angepasste) für prag, prinz und kompr
NISCHE = {} if not _WN.AN or "nische" in (os.environ.get("KT_AUS") or "").split(",") else {
    ("Arabische Bürger", "Ra'am"): [[0.60, 1.0, 1.0, 0.70], [0.05, 0.70, 1.0, 0.40], [0.0, 0.10, 1.0, 0.10]],
    ("Arabische Bürger", "Hadash"): [[1.0, 0.80, 0.45, 0.35], [1.0, 0.90, 0.35, 0.30], [0.90, 1.0, 0.20, 0.10]],
    ("Arabische Bürger", "Balad"): [[0.25, 0.05, 0.05, 0.0], [0.95, 0.40, 0.20, 0.0], [1.0, 1.0, 0.40, 0.0]],
    ("Arabische Bürger", "Ta'al"): [[0.35, 0.35, 0.30, 0.25], [0.30, 0.30, 0.30, 0.20], [0.20, 0.20, 0.20, 0.10]]}
# 305 (Eichrunde 1.2, Ziel 8) Auch die Liste von 2015 aus Jüdischem Heim und Tkuma hatte zwei Nischen. Bennett und Schaked zogen die Pragmatischen,
# Tkuma (Ariel, Smotrich) die Kompromisslosen und die Nationalharedim (IDI zur Wahl 2021, Nationalharedim 42 % Religiöser Zionismus, 4 % Yamina).
# Vorher hing jeder Flügel im selben Verhältnis an beiden, bei beiden doppelt so fest, wenn er kompromisslos war. Je Flügel (Hauptströmung,
# Kahanisten, Moderate, Nationalliberale) für prag, prinz und kompr. Das Ergebnis der Liste bleibt gleich
if _WN.AN and "nische_nr" not in (os.environ.get("KT_AUS") or "").split(","):
    NISCHE.update({("Nationalreligiöse", "Jüdisches Heim"): [[1.0, 0.75, 0.10, 0.15], [0.95, 0.60, 0.10, 0.15], [0.80, 0.35, 0.10, 0.15]],
                   ("Nationalreligiöse", "Tkuma"): [[0.50, 0.60, 0.10, 0.10], [0.80, 0.85, 0.10, 0.10], [0.98, 0.75, 0.10, 0.05]]})
# 305 dazu eine Korrektur an der Startbindung ohne Liste, als Faktor je Flügel und Anteil. Der Likud hatte bei den kompromisslosen
# Nationalreligiösen der Hauptströmung doppelt so feste Wähler wie bei den pragmatischen, obwohl er dort links von allen anderen steht.
NISCHE_F = {("Nationalreligiöse", "Likud", "Hauptströmung"): (1.1, 1.0, 0.1), ("Nationalreligiöse", "Likud", "Moderate"): (1.0, 1.0, 0.5), ("Nationalreligiöse", "Likud", "Nationalliberale"): (1.0, 1.0, 0.5)}
# 311 (Eichrunde 1.2, Kulanu a und 201, Berichtigung der Startdaten) Aus der alten Eichung hing in der Hauptströmung der Säkularen Peripherie kein einziger
# Pragmatischer an seiner Partei (Likud 0,02), jeder Prinzipientreue dagegen ganz fest (1,0). Kulanu holte dort deshalb mehr als der Likud
NISCHE_FEST = {("Säkulare Peripherie", "Likud", "einziger"): (0.6, 0.85, 0.9), ("Säkulare Peripherie", "Likud", "Mitte"): (0.25, 0.25, 0.2)}
def _nischen_faktor():
    if not _WN.AN or "nische_nr" in (os.environ.get("KT_AUS") or "").split(","): return
    for (m, p, fl), f in NISCHE_FEST.items():
        nam = [x["name"] for x in M.D["fluegel"][m]]
        if fl in nam and (m, p) in PAARE and "bindung_sp" not in (os.environ.get("KT_AUS") or "").split(","): w = np.array(fl_werte(m, p), float); w[:, nam.index(fl)] = f; fl_setzen(m, p, w)
    for (m, p, fl), f in NISCHE_F.items():
        nam = [x["name"] for x in M.D["fluegel"][m]]
        if fl in nam and (m, p) in PAARE: w = np.array(fl_werte(m, p), float); w[:, nam.index(fl)] *= np.array(f); fl_setzen(m, p, w)
PARTNER_WAHLEN = {"Hatnua": 1}   # (Ü) gegründet Ende 2012, eine Wahl (2013) vor dem Start
def _partner_binden():
    """v338 (Entscheidung vom 4. Dezember 2026) Wer 2015 an eine gemeinsame Liste gebunden war, hing an der Liste, nicht an einem
    Partner. In jedem Zielmilieu, das mehrere Partner ansprechen, bekommen sie deshalb dieselbe Bindung wie der stärkste von ihnen.
    Wen der Wähler auf der Liste nimmt, entscheiden Position, Kandidat und der Ausgangswert je Partei nach Wähleranteil (WAEHLER_ANTEIL)."""
    for L0, ps in _START_LISTEN.items():
        if len(ps) < 2: continue
        tot = sum(WAEHLER_ANTEIL.get(q, 1) for q in ps)
        for q in ps: START_VERSATZ[q] = ASC_VERSATZ[q] = _math.log(WAEHLER_ANTEIL.get(q, 1) / tot)   # Ausgangswert je Partei auch auf der Liste von 2015
        for m in dict.fromkeys(m for q in ps for m in _mm.ZIELMILIEUS.get(q, [])):
            mit = [q for q in ps if m in _mm.ZIELMILIEUS.get(q, []) and (m, q) in PAARE]
            if len(mit) < 2: continue
            hoch = np.max([fl_werte(m, q) for q in mit], axis=0)   # je Flügel der stärkste Partner
            for q in mit:
                # Berichtigung der Startdaten (Entscheidung von Pascal vom 8. Dezember 2026). Ein Partner, der 2015 erst eine Wahl alt
                # war, hat höchstens die Bindung einer Partei dieses Alters (Doc, ein Viertel je Wahl). Hatnua trat 2013 zum ersten
                # Mal an, vorher stand sie über die Liste auf dem Wert der Arbeitspartei (0,50). Schalter KT_AUS=partner_alter
                n_ = PARTNER_WAHLEN.get(q) if "partner_alter" not in _os_aus() else None
                # 166, 169 (Pascal, 31. Dezember 2026) jeder Partner bindet nach seiner eigenen Stärke, halb so viele Wähler, halb so viel Bindung
                eig = hoch * (WAEHLER_ANTEIL.get(q, 1) / max(WAEHLER_ANTEIL.get(x, 1) for x in mit)) if PARTNER_EIGEN else hoch
                if (m, q) in NISCHE and np.shape(NISCHE[(m, q)]) == np.shape(eig): eig = np.array(NISCHE[(m, q)], float)
                fl_setzen(m, q, eig if n_ is None else np.minimum(eig, 1.0 - 0.75 ** n_))

def _partner_eichen(ziel, runden=40):
    """v338 (Entscheidung vom 4. Dezember 2026) Partner einer Liste von 2015 bekommen ihre eigenen Wähler. Die Bindung jedes Partners
    in seinen Zielmilieus wird so geeicht, dass er auf der Liste etwa seinen Anteil am Listenschlüssel an Wählern hat (unter den
    Partnern, die das Milieu ebenfalls ansprechen). Die Hauptpartei des Milieus bleibt auf der Obergrenze. Das Ergebnis 2015 bleibt
    gleich, die Ausgangswerte werden im selben Zug nachgezogen. Vorher hatten Tkuma, Hatnua, Balad und Ta'al auf ihrer Liste fast
    keine eigenen Wähler (Tkuma 0 %) und fielen ohne die Liste weg"""
    global VG
    D = M.D; ziele = []
    for L0, ps in _START_LISTEN.items():
        if len(ps) < 2: continue
        for p in ps:
            for m in _mm.ZIELMILIEUS.get(p, []):
                mit = [q for q in ps if m in _mm.ZIELMILIEUS.get(q, [])]
                if len(mit) < 2 or ANKER.get(m) == p or (m, p) not in PAARE: continue
                ziele.append((L0, p, m, SCHLUESSEL.get(p, 1) / sum(SCHLUESSEL.get(q, 1) for q in mit), mit))
    # v338 (L) Versatz je Partner so eichen, dass jeder landesweit seinen Wähleranteil auf der Liste hat. Fest ln(Anteil) reichte nicht,
    # die Liste Yachad wurde über Otzma geeicht und Yachad holte bei den Ultraorthodoxen mehr als Shas an Ausgangswert
    gw = np.array([sum(R["wb"] * R["anteile"][m] for R in D["regionen"].values()) * D["anteile"][m].get(a, 0.0) for (m, a) in _mm.GRUPPEN])
    for _ in range(25):
        anteile_land(asc=ASC_START); sp = np.array(M.R["share_P"])
        for L0, ps in _START_LISTEN.items():
            if len(ps) < 2: continue
            x = {q: float((sp[:, PARTEIEN.index(q)] * gw).sum()) for q in ps}; tx = sum(x.values()) or 1.0
            tw = sum(WAEHLER_ANTEIL.get(q, 1) for q in ps)
            for q in ps: ASC_VERSATZ[q] += (0.6 / _WN.WERT["laune"] if _WN.AN else 0.7) * _math.log(max(WAEHLER_ANTEIL.get(q, 1) / tw, 1e-6) / max(x[q] / tx, 1e-6))
            # so normiert, dass die Summe von e hoch Versatz 1 ist. Dann ergibt die Liste wieder genau ihren Wert (ln der Summe der Parteiwerte)
            lse = _math.log(sum(_math.exp(ASC_VERSATZ[q]) for q in ps))
            for q in ps: ASC_VERSATZ[q] -= lse; START_VERSATZ[q] = ASC_VERSATZ[q]
        eich_schritt(ziel, lambda: anteile_land(asc=ASC_START))
    if not ziele: return
    vg = np.array(VG, float)
    for _ in range(runden):
        anteile_land(asc=ASC_START); sp = np.array(M.R["share_P"])
        for L0, p, m, t, mit in ziele:
            gi = [g for g, (mm, a) in enumerate(_mm.GRUPPEN) if mm == m]
            w = np.array([D["anteile"][m].get(_mm.GRUPPEN[g][1], 0.0) for g in gi])
            liste = sum(float((sp[gi, PARTEIEN.index(q)] * w).sum()) for q in mit)
            ist = float((sp[gi, PARTEIEN.index(p)] * w).sum()) / max(liste, 1e-9)
            i = PAARE.index((m, p)); vg[i] = min(1.0, max(0.0, vg[i] + 0.25 * (t - ist)))
        VG = vg.copy(); globals()["VG"] = VG
        eich_schritt(ziel, lambda: anteile_land(asc=ASC_START))
    for _ in range(10):
        eich_schritt(ziel, lambda: anteile_land(asc=ASC_START))
# die Eichung des Starts läuft am Ende des Moduls, wenn alle Teile des Modells (Teilung ähnlicher Parteien) definiert sind
ZIEL_2015 = None   # v337 Zielanteile der Startwahl, einmal ohne Spielzusätze gerechnet (für die Eichung)
def setze_listen(listen):
    """listen: Name -> Parteien. Jede Partei des Modells muss genau einmal vorkommen.
    Gibt die Ausgangswerte je Liste zurück (gemeinsame Liste ln der Summe der e hoch Parteiwert)."""
    global V, V2
    alle = sorted(p for ps in listen.values() for p in ps)
    assert alle == sorted(PARTEIEN), "jede Partei genau einmal"
    LISTEN.clear(); LISTEN.update({L: list(ps) for L, ps in listen.items()})
    LN[:] = list(listen)
    _mm.P_LISTE[:] = [LN.index(next(L for L in LN if p in LISTEN[L])) for p in PARTEIEN]; globals()["P_LISTE"] = _mm.P_LISTE
    kand = _mm.KANDIDATEN; _mm.CHEF_STATT.clear()
    if not KAND_START: KAND_START.update(dict(kand))
    for L, ps in listen.items():
        # An der Spitze steht die erste Partei der Liste (die stärkste oder die, der die Spitze zugesagt wurde, so stellt das Ereignis
        # Listen sie auf). Vorher entschied der Listenschlüssel von 2015 und danach der Ausgangswert, auf einer neuen Liste aus
        # einer großen und einer kleinen Partei konnte so der Chef der kleinen Spitzenkandidat sein
        kopf = ps[0]
        _mm.LISTEN_KOPF[L] = kopf
        if L in _START_LISTEN and _START_LISTEN[L] == list(ps): basis = KAND_START.get(L, _CHEFS.get(kopf, ("?", 20, 50, "")))
        else: basis = _CHEFS.get(kopf, ("?", 20, 50, ""))
        kand[L] = _aktuell(kopf, basis)
        for p in ps:
            if p != kopf and p in _CHEFS: _mm.CHEF_STATT[p] = _aktuell(p, _CHEFS[p])
    _mm._TEIL[0] = {"ki": M._ki()}   # Zwischenspeicher nur für diesen Aufruf (Laufzeit, gleiches Ergebnis)
    try:
        V = vorb(P)
        V2 = vorb({k: v for k, v in P.items() if k not in ("rel_grenze", "klientel", "rel_grenze_anteil")}, ohne_punkte=bool(AUSN_FREI)) if AUSN and not _WN.AN else None
        if _WN.AN: V["issue"] = np.broadcast_to(np.zeros((1, 1, 1)), V["issue"].shape)   # das neue Modell braucht die Nähe je Stützstelle nicht, nur ihre Zahl
    finally: _mm._TEIL[0] = None
    _v2_frei(V2)
    globals()["cap"] = V["cap"]
    # Ausgangswert je Partei. Die Liste selbst hat keinen Wert, jede Partei bringt ihren eigenen mit (Wert ihrer Liste von 2015 plus
    # geeichter Versatz, seit jeder Wahl halbiert). Wie die Partner ihre Liste aufstellen, ändert daran nichts
    out = {L: 0.0 for L in listen}
    ASC_VERSATZ.clear(); ASC_ZIEL.clear()
    for p in PARTEIEN: ASC_VERSATZ[p] = PARTEI_ASC.get(p, 0.0)
    return out

def bindung_menge(m, p):
    """Bindung der Wähler im Milieu m an die Partei p (0 ohne Paar)."""
    return float(VG[PAARE.index((m, p))]) if (m, p) in PAARE else 0.0

def bindung_plus(m, p, x):
    """v338 (Rabbiner) Bindung im Milieu m an die Partei p um x ändern, legt das Paar bei Bedarf an."""
    global VG, PAARE
    if (m, p) in PAARE:
        i = PAARE.index((m, p)); VG[i] = max(0.0, min(1.0, VG[i] + x))
    elif x > 0:
        PAARE = list(PAARE) + [(m, p)]; VG = np.concatenate([VG, np.array([min(1.0, x)], float)])
    globals()["PAARE"] = PAARE; globals()["VG"] = VG

# ---- neue Parteien (Dynamisches Parteiensystem, Parteiidentifikation neuer Parteien) ----
# 349 (Folgeauftrag zu v45, Punkt 1 c, Berichtigung nach dem Doc, Messschalter KT_AUS=bindung_gruppen). Doc Parteiidentifikation,
# Abspaltung, „in den Gruppen des Flügels wandert sofort die Hälfte der Bindung an die Mutterpartei zur neuen Partei“. Gruppen sind
# Milieu und Anteil. Der Code nahm die Hälfte der Bindung im ganzen Milieu, über alle Anteile, auch wenn nur die Prinzipientreuen
# gingen (eine Abspaltung mit 4 Sitzen halbierte die Bindung aller Traditionellen an den Likud)
BINDUNG_GRUPPEN = "bindung_gruppen" not in (os.environ.get("KT_AUS") or "").split(",")
# 350 (Nachtrag 1 zum Folgeauftrag zu v45, Entscheidung von Pascal vom 16. Dezember 2026, als Mechanismus hinter Schalter
# KT_AN=neuheit_unmut, Werte S). Neue Parteien ziehen Enttäuschte, nicht alle. Der Sog einer neuen Partei (Höhe wie der
# Neuheitsbonus 183, Bekanntheit und Ansehen des Gründers als Glaubwürdigkeit) wirkt je Gruppe nach ihrer Unzufriedenheit mit
# ihren bisherigen Parteien und nach ihrer schwachen Bindung. Unzufriedenheit ist die vorhandene Laune bei der Wahl je Gruppe und
# Partei (ZUSATZ, kern/milieus.py, Koalitionsärger, Gespräche, Haftung fürs Ressort, erwartete Koalition, Themen, Freude und
# Ärger), nur ihr negativer Teil, gewichtet mit dem Anteil, den die Gruppe der Partei heute gibt. Bindung ist die laufende Bilanz
# (Wert je Anteil und Flügel, Anteil an der Obergrenze), ebenso gewichtet. Faktor je Gruppe min(1, Unzufriedenheit / NEU_U_REF)
# mal (1 minus Bindung), festgehalten am Tag der Gründung. Ein Teil (NEU_SCHNELL_TEIL) ist früher Hype und klingt mit
# NEU_SCHNELL_HALB ab (New Hope), der Rest klingt wie jeder Ausgangswert ab (Halbwertszeit ein Jahr), ob die Wähler bleiben,
# regeln danach Laune und Bindung. Parteien zum Start bekommen nichts, die Startwahl bleibt unberührt
NEU_UNMUT = "neuheit_unmut" in (os.environ.get("KT_AN") or "").split(",")
NEU_U_REF = float(os.environ.get("KT_NEU_U_REF", "0.5"))            # (S) Unzufriedenheit, ab der der volle Sog wirkt
NEU_SCHNELL_TEIL = float(os.environ.get("KT_NEU_SCHNELL", "0.5"))   # (S) Teil des Sogs, der früher Hype ist
NEU_SCHNELL_HALB = float(os.environ.get("KT_NEU_SCHNELL_HALB", "6"))  # (S) Halbwertszeit dieses Teils in Wochen
NEU_SOG = {}   # Partei -> {"f": Faktor je Gruppe, "schnell": Teil, "rest": Teil, "datum": Gründung}
NEU_SOG_LOG = []   # nur Messung, [Partei, Sog, Faktor je Milieu (Mittel über die Anteile)]
def neu_sog_log(name, n, f):
    if name == "__probe__": return
    mil = {}
    for g, (m, a) in enumerate(_mm.GRUPPEN): mil.setdefault(m, []).append(float(f[g]))
    NEU_SOG_LOG.append([name, round(float(n), 3), {m: round(sum(v) / len(v), 3) for m, v in mil.items()}])
def unmut_faktor():
    """Faktor je Gruppe für den Sog einer neuen Partei (350). Mit den Parteien von heute, vor dem Einfügen der neuen Partei."""
    G = len(_mm.GRUPPEN); n = len(PARTEIEN)
    sp = getattr(M, "R", None); sp = sp.get("share_P") if isinstance(sp, dict) else None
    if sp is None or sp.shape[0] != G or sp.shape[1] > n: return np.ones(G)
    if sp.shape[1] < n: sp = np.hstack([sp, np.zeros((G, n - sp.shape[1]))])   # Parteien ohne neues Gleichgewicht seit dem Einfügen (Zehut), neue Parteien stehen hinten
    Z = np.zeros((G, n)); Zq = ZUSATZ if ZUSATZ is not None else globals().get("ZUSATZ_ALT")   # nach einer Gründung bis zur nächsten Woche die Laune davor
    if Zq is not None and Zq.shape[0] == G and Zq.shape[1] <= n: Z[:, :Zq.shape[1]] = Zq
    U = (sp * np.maximum(0.0, -Z)).sum(1) / np.maximum(1e-9, sp.sum(1))
    B = np.zeros(G)
    for j, p in enumerate(PARTEIEN):
        for g, (m, a) in enumerate(_mm.GRUPPEN):
            if sp[g, j] <= 0 or (m, p) not in PAARE: continue
            try:
                w = fl_werte(m, p); fw = np.array([x["anteil"] for x in M.D["fluegel"][m]], float); fw = fw / (fw.sum() or 1)
                B[g] += sp[g, j] * float((w[_mm.ANT.index(a)] * fw).sum())
            except Exception: pass
    B = B / np.maximum(1e-9, sp.sum(1))
    return np.minimum(1.0, U / NEU_U_REF) * (1.0 - np.clip(B, 0.0, 1.0))
def neu_sog_matrix():
    Z = np.zeros((len(_mm.GRUPPEN), len(PARTEIEN)))
    for p, e in NEU_SOG.items():
        if p in PARTEIEN and len(e["f"]) == Z.shape[0]: Z[:, PARTEIEN.index(p)] += (e["schnell"] + e["rest"]) * e["f"]
    return Z
def neue_partei(name, position, zielmilieus, mutter=None, gruppen_milieus=(), bindung_anteil=0.5, asc=0.0, klientel=False, gruppen=None):
    """Fügt eine Partei ins Wählermodell ein. Bei einer Abspaltung wandert in den Milieus des Flügels die Hälfte der Bindung
    an die Mutter zur neuen Partei (S). Haltung zu den Kerninteressen wie die Mutter, sonst 0. Danach setze_listen aufrufen."""
    global VG, PAARE
    assert name not in PARTEIEN
    _f_unmut = unmut_faktor() if (NEU_UNMUT and asc > 0) else None   # 350, vor dem Einfügen
    PARTEIEN.append(name)
    M.D["positionen"][name] = {x: float(position[x]) for x in ACH}
    _mm.ZIELMILIEUS[name] = list(zielmilieus); _mm.KURZ[name] = name
    for k in M.D["kerninteressen"]:
        k["parteien"][name] = k["parteien"].get(_mm.KURZ.get(mutter, ""), 0) if mutter else 0
    if klientel: _mm.KLIENTEL.add(name)
    _mm.NEUE_PARTEIEN.add(name); NEU_DRANG[name] = gedraengt(name)
    neu_paare, neu_vg = [], []
    if BINDUNG_GRUPPEN and gruppen and mutter:
        PARTEI_ASC[name] = asc
        for m in sorted({m_ for m_, _ in gruppen}):
            if (m, mutter) not in PAARE: continue
            zeilen = [_mm.ANT.index(a_) for m_, a_ in gruppen if m_ == m and a_ in _mm.ANT]
            w = fl_werte(m, mutter); neu = np.zeros_like(w)
            for z in zeilen: neu[z, :] = w[z, :] * bindung_anteil; w[z, :] -= neu[z, :]
            fl_setzen(m, mutter, w); fl_setzen(m, name, neu)
        gruppen_milieus = ()
    for m in gruppen_milieus:
        if mutter and (m, mutter) in PAARE:
            i = PAARE.index((m, mutter)); teil = VG[i] * bindung_anteil
            VG[i] -= teil; neu_paare.append((m, name)); neu_vg.append(teil)
            if (m, mutter) in BIND_FL: BIND_FL[(m, name)] = BIND_FL[(m, mutter)].copy()   # dieselbe Verteilung auf die Flügel wie die Mutter
    PAARE = list(PAARE) + neu_paare; VG = np.concatenate([VG, np.array(neu_vg, float)])
    globals()["PAARE"] = PAARE; globals()["VG"] = VG
    PARTEI_ASC[name] = asc
    if asc and name != "__probe__": NEU_REST[name] = asc
    if _f_unmut is not None:   # 350, Sog je Gruppe statt Ausgangswert für alle
        PARTEI_ASC[name] = 0.0; NEU_REST.pop(name, None)
        NEU_SOG[name] = {"f": _f_unmut, "schnell": asc * NEU_SCHNELL_TEIL, "rest": asc * (1.0 - NEU_SCHNELL_TEIL)}; neu_sog_log(name, asc, _f_unmut)
    _mm.P_LISTE = np.zeros(len(PARTEIEN), int); globals()["P_LISTE"] = _mm.P_LISTE

# Neuheitsbonus (Entscheidung von Pascal vom 8. Dezember 2026, Werte S). Jede neue Partei mit bekannter Spitze bekommt zum Start einen
# Ausgangswert, der wie jeder Ausgangswert mit der Zeit abklingt (Halbwertszeit ein Jahr, ausgangswert_zeit). Voll ab Bekanntheit 80,
# nichts bis 40 (die Schwelle, ab der ein Parteiloser gründen kann). Gemessen trug eine neue Partei um eine bekannte Person ohne ihn
# höchstens 6 bis 7 %, echt 10 bis 20 % aus dem Stand (Gantz 12 bis 15 Sitze vor und 19 bis 24 nach der ersten Rede, Neue Hoffnung
# 15 bis 21 im Dezember 2020, Yesh Atid 19 Sitze 2013). Schalter KT_AUS=neuheit, Messgröße KT_NEU_BONUS
NEU_BONUS = float(os.environ.get("KT_NEU_BONUS", "1.0"))
# CQ (Entscheidung von Pascal vom 8. Dezember 2026). Bonus mal Ansehen, null bei 30, voll ab 60. Gegenprobe Barak 2019 mit wenigen
# Sitzen. CP (als Messung entschieden). Halbwertszeit drei Monate statt ein Jahr, fällt Gantz bis zur Wahl deutlich ab, sechs Monate.
# KT_NEU_HALB ist die Halbwertszeit des Neuheitsbonus in Jahren, KT_NEU_ANSEHEN=0 schaltet den Faktor Ansehen ab
# Nachtrag 8. Dezember 2026 (nach der Vorgabe von Pascal zu CP, „fällt Gantz bis zur Wahl deutlich ab, nimm sechs Monate“). Gemessen
# v184 mit drei Monaten, Gantz beim Ereignis Listen 9 bis 17 % (Mitte 12 %, etwa 17 Sitze), an der Wahl allein Mitte 10,5 Sitze.
# Seit 192 gründet er erst kurz vor dem Ereignis Listen, bis zur Wahl sind es dann 17 bis 18 Wochen. Standard jetzt 0,5 Jahre
NEU_HALB = float(os.environ.get("KT_NEU_HALB", "0.5")); NEU_ANSEHEN = os.environ.get("KT_NEU_ANSEHEN", "1") == "1"
NEU_REST = {}   # Partei -> Teil ihres Ausgangswerts, der Neuheitsbonus ist (für eine eigene Halbwertszeit)
GEDRAENGT_JAHRE = 4
NEU_DRANG = {}   # Partei -> {Milieu: Teil des Neuheitsbonus, der dort zählt}
def gedraengt(name):
    """242 (Pascal, 31. Dezember 2026) Statt einer Grenze für Neugründungen. Je Milieu einzeln, jede andere Partei aus den letzten 4 Jahren, die es als
    Haupt- oder Nebenmilieu hat, halbiert dort den Neuheitsbonus der nächsten."""
    from .finanzen import _S
    s = _S[0] if _S else None; seit = getattr(s, "partei_seit", None) or {}; out = {}
    if not _WN.AN or s is None: return out
    neu = [p for p, d in seit.items() if p != name and p in PARTEIEN and p not in AUS_PARTEIEN and (s.datum - d).days < 365 * GEDRAENGT_JAHRE]
    for m in MIL:
        n = sum(m in (_mm.ZIELMILIEUS.get(p) or ()) for p in neu)
        if n: out[m] = 0.5 ** n
    return out
def neuheitsbonus(bek, bel=None, name=None):
    if "neuheit" in _os_aus(): return 0.0
    if name and _WN.AN and NEU_ANSEHEN:
        # 283 (Pascal, 31. Dezember 2026, Gantz war kein Unbekannter, sondern der nächste Hoffnungsträger der Mitte) Es zählt, wie beliebt jemand im
        # eigenen Milieu ist, null bei 50, voll ab 75 (S). Mit dem Schnitt aller Milieus bekam Gantz nur den halben Bonus, weil ihn
        # Haredim und Nationalreligiöse nicht mögen, ein in allen Milieus blasser Unbekannter mehr als er
        from .finanzen import _S
        q = next((q for q in getattr(_S[0] if _S else None, "politiker", None) or () if q["name"] == name), None)
        if q is not None and q.get("milieu") in MIL:
            return NEU_BONUS * max(0.0, min(1.0, (float(bek) - 40.0) / 40.0)) * max(0.0, min(1.0, (_WN.beliebtheit(q, q["milieu"]) - 50.0) / 25.0))
    x = NEU_BONUS * max(0.0, min(1.0, (float(bek) - 40.0) / 40.0))
    if NEU_ANSEHEN and bel is not None: x *= max(0.0, min(1.0, (float(bel) - 30.0) / 30.0))
    if NEU_FAKTOR: x *= BIND_FAKTOR   # 355 (FCB, Vorschlag), der Neuheitsbonus wächst mit dem Gewicht der Bindung
    return x
# 355 (FCB, Nachtrag 2 zu Folgeauftrag zu v46, Vorschlag hinter Schalter KT_AN=neuheit_faktor, Wert S). Mit stärkerer Bindung verlieren neue
# Parteien gegen die alten, weil der Neuheitsbonus (höchstens 1,0) gleich bleibt und die Bindung (höchstens 0,9 mal Faktor) wächst. Beide
# Werte waren gegeneinander geeicht. Mit dem Schalter wächst der Neuheitsbonus mit demselben Faktor
NEU_FAKTOR = "neuheit_faktor" in (os.environ.get("KT_AN") or "").split(",")

PROBE_AN = [None]; PROBE_AUS = [None]   # vom Modul politiker gesetzt
def probeumfrage(position, ziel, kand, mutter, gruppen_milieus, listen, bonus_faktor=1.0):
    """v338 (Befund 121, Entscheidung 4.12.) Probeumfrage für eine Partei, die es noch nicht gibt, mit Position, Zielmilieus und
    Spitzenkandidat. Sie wird nur für die Rechnung eingefügt und danach ganz entfernt. Gibt ihre Sitze zurück."""
    global VG, PAARE, ZUSATZ, ASC_AKTUELL
    from . import wahl as _wa
    name = "__probe__"
    alt = dict(PAARE=list(PAARE), VG=np.array(VG, float), ZUSATZ=ZUSATZ, ASC=ASC_AKTUELL, R=getattr(M, "R", None), FL={k: v.copy() for k, v in BIND_FL.items()}, TF=TEILUNG_F[0])
    try:
        # 192 (CS). bonus_faktor ist der Teil des Neuheitsbonus, der am Wahltag noch übrig ist, wenn heute gegründet wird
        neue_partei(name, position, ziel, mutter=mutter, gruppen_milieus=gruppen_milieus, asc=(neuheitsbonus(kand[1], kand[2], kand[0]) * bonus_faktor) if kand else 0.0)
        # Die Probepartei bekommt ihre Haltung zu den Kerninteressen nach derselben Regel wie eine gegründete Partei (Haltung neuer
        # Parteien). Vorher stand sie bei allen Kerninteressen auf 0 und lag damit in jedem Milieu 0,30 bis 0,45 Nutzen hinter jeder
        # bestehenden Partei, die Probeumfrage zeigte Gantz bei 6 Sitzen (Folgeauftrag zu v8, Punkt 2)
        if PROBE_AN[0] and "probe_ki" not in _os_aus(): PROBE_AN[0](name, position, ziel, mutter)
        _mm.KANDIDATEN[name] = kand; _mm.KAND_POS[name] = dict(position)
        CHEF_AKTUELL[name] = tuple(kand)   # der Kandidat der Probepartei zählt mit seinen eigenen Werten
        L2 = {L: list(ps) for L, ps in listen.items()}; L2[name] = [name]
        a, _ = anteile_land(asc=setze_listen(L2))
        return 120 * a.get(name, 0.0) * (1 - ANDERE_ANTEIL)   # Sitze nach Anteil, ohne die Hürde (Ü, wie eine Sitzschätzung)
    finally:
        if PROBE_AUS[0]: PROBE_AUS[0](name)
        if name in PARTEIEN: PARTEIEN.remove(name)
        M.D["positionen"].pop(name, None); _mm.ZIELMILIEUS.pop(name, None); _mm.HAUPTZIEL.pop(name, None); _mm.KURZ.pop(name, None)
        for k in M.D["kerninteressen"]: k["parteien"].pop(name, None)
        _mm.KLIENTEL.discard(name); _mm.NEUE_PARTEIEN.discard(name); PARTEI_ASC.pop(name, None); NEU_SOG.pop(name, None); NEU_DRANG.pop(name, None)
        _mm.KANDIDATEN.pop(name, None); _mm.KAND_POS.pop(name, None); _mm.LISTEN_KOPF.pop(name, None)
        CHEF_AKTUELL.pop(name, None); CHEF_BEIM_START.pop(name, None)
        PAARE = alt["PAARE"]; VG = alt["VG"]; globals()["PAARE"] = PAARE; globals()["VG"] = VG
        BIND_FL.clear(); BIND_FL.update(alt["FL"])
        _mm.P_LISTE = np.zeros(len(PARTEIEN), int); globals()["P_LISTE"] = _mm.P_LISTE
        setze_listen({L: list(ps) for L, ps in listen.items()})
        ZUSATZ = alt["ZUSATZ"]; ASC_AKTUELL = alt["ASC"]; M.R = alt["R"]
        # 250 (Berichtigung, Bericht v31, wie 243 und 245). Die Probeumfrage ließ die Teilung ähnlicher Parteien (TEILUNG_F) aus ihrer
        # gedachten Rechnung stehen, die nächste echte Umfrage rechnete damit weiter. Schalter KT_AUS=teilung_rein2
        if "teilung_rein2" not in _os_aus(): TEILUNG_F[0] = alt["TF"]

BINDUNG_SCHNELL = {}   # v338 (Lücke 103) (Milieu, Partei) -> verbleibende Wahlen
BIND_START_ZIEL = "bindung_start_ziel" in (os.environ.get("KT_AN") or "").split(",")   # Vorschlag FDI, nicht im Standard
_ZIEL0 = {}; _ZIEL0_FERTIG = [False]
KAND_START = {}; CHEF_AKTUELL = {}; CHEF_BEIM_START = {}; SICHT = {}
_OS_AUS = frozenset(filter(None, os.environ.get("KT_AUS", "").split(",")))   # Laufzeit, die Umgebung wird einmal gelesen (gleiches Ergebnis)
def _os_aus():
    return _OS_AUS

TEILUNG_F = [None]   # Teilung je Gruppe, Partei und Flügel aus dem letzten Aufruf von _teilung
_AEHN = {}   # Laufzeit: letzte Ähnlichkeit der Parteien mit ihrem Schlüssel
def _teilung():
    """v337 (Lücke 5, Doc Neue und ähnliche Parteien). Das Gewicht einer Partei bei einer Teilgruppe wird geteilt durch 1 plus
    die Ähnlichkeit zu jeder Partei in Reichweite, die dort mindestens so stark ist (Anteile der letzten Rechnung, Ü).
    Ähnlichkeit ist 1 minus mittlerer Abstand auf den 5 Achsen durch 30. Parteien ohne Sitz zählen nur zum Anteil
    Sichtbarkeit (SICHT, ln v). Rückgabe ln des Faktors je Gruppe und Partei, im Modell durch tau geteilt."""
    G, Pn = len(GRUPPEN), len(PARTEIEN)
    out = np.zeros((G, Pn)); hat = False
    for j, p in enumerate(PARTEIEN):
        if SICHT.get(p): out[:, j] += SICHT[p]; hat = True
    R = getattr(M, "R", None)
    if R is not None and R["share_P"].shape == (G, Pn) and "ok" in (V or {}):
        pos = M.D["positionen"]; ok = V["ok_any"] if "ok_any" in V else (V["ok"].any(-1) if V["ok"].ndim == 3 else V["ok"])
        # Laufzeit: die Ähnlichkeit hängt nur an Parteien, Positionen, Listen und Räten. Solange die gleich sind, gilt das letzte Feld
        _ak = (tuple(PARTEIEN), tuple(tuple(pos[p][a] for a in ACH) if p in pos else None for p in PARTEIEN), tuple(int(x) for x in P_LISTE[:Pn]), tuple(sorted(_mm.RAT)))
        if _AEHN.get("k") == _ak: aehn = _AEHN["v"]
        else:
            aehn = np.zeros((Pn, Pn))
            for i, p in enumerate(PARTEIEN):
                for k, q in enumerate(PARTEIEN):
                    # v338 (Befund 125) zwei Parteien mit eigenem Rat sind keine Ersatzparteien füreinander, ihre Wähler folgen verschiedenen
                    # Rabbinern (Shas und UTJ)
                    if p in _mm.RAT and q in _mm.RAT: continue
                    if i != k and p in pos and q in pos and P_LISTE[i] != P_LISTE[k]:
                        d = sum(abs(pos[p][a] - pos[q][a]) for a in ACH) / len(ACH)
                        aehn[i, k] = max(0.0, 1 - d / 30)
            aehn.flags.writeable = False; _AEHN["k"] = _ak; _AEHN["v"] = aehn
        if aehn.any():
            # Teilung je Flügel (Folgeauftrag zu v7, Punkt 4). Seit die Bindung je Anteil und Flügel geführt wird, gilt auch hier die Zelle:
            # wie stark die ähnliche Partei ist, zählt im Flügel, und frei ist nur, wer in der Zelle nicht gebunden ist. Vorher zählte
            # der Wert des Milieus, Otzma galt in der radikalen Rechten (dort Hauptpartei) zu 80 % als frei und verlor als kleinste der
            # drei ähnlichen Parteien 0,89 Nutzen bei den Pragmatischen
            # v338 (Befund 125) Wähler, die an eine Partei gebunden sind, teilen sich nicht. Die Teilung trifft nur den ungebundenen Teil
            # v338 (Befund 118) weich statt hart. Eine ähnliche Partei zählt mit ihrer Stärke im Verhältnis, höchstens voll
            Fz = max(len(v) for v in M.D["fluegel"].values())
            spf = R.get("share_PF")
            if spf is None or spf.shape != (G, Fz, Pn): spf = np.repeat(np.asarray(R["share_P"])[:, None, :], Fz, axis=1)
            frei = np.ones((G, Fz, Pn))
            for (m, p) in PAARE:
                if p not in PARTEIEN: continue
                w = fl_werte(m, p)
                for ai, a in enumerate(ANT):
                    if (m, a) in GRUPPEN: frei[GRUPPEN.index((m, a)), :w.shape[1], PARTEIEN.index(p)] = 1.0 - w[ai]
            verh = np.minimum(1.0, spf[:, :, None, :] / np.maximum(spf[:, :, :, None], 1e-9))   # (G,F,i,k) Stärke von k gegen i
            fak = 1.0 + (aehn[None, None, :, :] * verh * np.asarray(ok, float)[:, None, None, :]).sum(-1)   # (G,F,P)
            t3 = -np.log(fak) * np.clip(frei, 0.0, 1.0)
            if (fak > 1).any(): hat = True
            out3 = out[:, None, :] + t3
            gf = np.array([[x["anteil"] for x in M.D["fluegel"][m]] + [0.0] * (Fz - len(M.D["fluegel"][m])) for (m, a) in GRUPPEN])   # (G,F)
            TEILUNG_F[0] = out3.transpose(0, 2, 1)   # (G,P,F) für das Modell
            return (out3 * gf[:, :, None]).sum(1)    # Mittel über die Flügel, für Aufrufer ohne Flügel
    TEILUNG_F[0] = None
    return out if hat else None
def _aktuell(partei, basis):
    """v337 (Lücke 3) Spitzenkandidat ist der aktuelle Chef. Bleibt der Chef von 2015, gilt der geeichte Wert plus die Änderung
    von Bekanntheit und Beliebtheit seit dem Start, ein neuer Chef zählt mit seinen eigenen Werten."""
    c = CHEF_AKTUELL.get(partei)
    if not c: return basis
    s0 = CHEF_BEIM_START.get(partei)
    # Der geeichte Wert gilt nur für Parteien, die es 2015 gab. Bei einer neuen Partei galt ihr Gründer als „Chef von 2015" mit dem
    # Ersatzwert (Bekanntheit 20, Ansehen 50, kein Milieu), seine Bekanntheit, sein Ansehen und „einer von uns" zählten nicht
    if s0 and s0[0] == c[0] and partei in _CHEFS: return (basis[0], max(1, basis[1] + c[1] - s0[1]), max(1, basis[2] + c[2] - s0[2]), basis[3])
    return c

def chefs_setzen(s, start=False):
    if _WN.AN: _WN.leute_setzen(s)
    # v338 (Lücke 67) Volkstribun als Chef, Verhältnisse seiner Partei anderthalbfach
    from . import politiker as _PO
    _mm.REL_FAKTOR.clear()
    for p_ in PARTEIEN:
        c_ = _PO.chef(s, p_)
        if c_ and c_["typ"] == "Volkstribun": _mm.REL_FAKTOR[p_] = 1.5
    # Frage FV (Folgeauftrag zu v33, Punkt A a, Vorschlag hinter KT_AN=tribun_kand). Das Doc sagt beim Volkstribun „Milieu-Verhältnisse
    # wirken bei ihm anderthalbfach“, der Code wendet das nur auf seine Partei an. Hier auch auf sein Ansehen als Kandidat je Milieu
    _mm.TRIBUNE.clear()
    if "tribun_kand" not in (os.environ.get("KT_AUS") or "").split(","):   # 287 (FV, Folgeauftrag zu v34, Entscheidung 4, Berichtigung nach dem Doc)
        for p_ in PARTEIEN:
            c_ = _PO.chef(s, p_)
            if c_ and c_["typ"] == "Volkstribun": _mm.TRIBUNE.add(c_["name"])
    from .politiker import chef
    CHEF_DA.clear()
    for p in PARTEIEN:
        ch = chef(s, p)
        if not ch: continue
        CHEF_DA.add(p)   # 361
        km = _MIL_KURZ.get(ch["milieu"], ch["milieu"]) if "_MIL_KURZ" in globals() else ch["milieu"]
        CHEF_AKTUELL[p] = (ch["name"], ch["bek"], ch["bel"], ch["milieu"])
        _mm.KAND_POS[p] = dict(ch["pos"])   # v338 (Befund 116b) Position des Chefs für „einer von uns“ nach Lage in den Spannen
        if start or p not in CHEF_BEIM_START: CHEF_BEIM_START[p] = CHEF_AKTUELL[p]

# 342 (Pascal, 1. Januar 2027, Kulanu sprang in der ersten Umfrage nach der Wahl 2015 in jeder Partie von 10 auf rund 15 Sitze). Was eine
# Wahl an der Bindung ändert, kam am Wahltag auf einen Schlag. Es verteilt sich jetzt über BIND_WOCHEN Wochen (S). Messschalter KT_AUS=bindung_verteilt
BIND_WOCHEN = int(os.environ.get("KT_BIND_WOCHEN") or 52)
def bindung_verteilen(s, vorher):
    """Nimmt die Änderung der letzten Wahl zurück und merkt sie vor. vorher ist (Milieu, Partei) -> Werte je Anteil und Flügel vor der Wahl."""
    offen = {}
    for m, p in list(PAARE):
        neu = np.array(fl_werte(m, p), float); alt = np.array(vorher[(m, p)], float) if (m, p) in vorher else np.zeros_like(neu)
        if alt.shape != neu.shape: continue
        d = neu - alt
        if np.abs(d).max() < 1e-4: continue
        offen[m + "|" + p] = (d / BIND_WOCHEN).tolist(); fl_setzen(m, p, alt)
    s.bindung_offen = {"wochen": BIND_WOCHEN, "schritt": offen}
def bindung_schritt(s):
    o = getattr(s, "bindung_offen", None)
    if not o or o["wochen"] <= 0: return
    o["wochen"] -= 1
    for k, d in o["schritt"].items():
        m, p = k.split("|", 1)
        if p not in PARTEIEN or p in AUS_PARTEIEN or (m, p) not in PAARE: continue
        w = np.array(fl_werte(m, p), float); d = np.array(d, float)
        if w.shape == d.shape: fl_setzen(m, p, np.clip(w + d, 0.0, 1.0))

def bindung_nach_wahl(listen, ohne_sitz=()):
    """v337 (Lücke 1) Nach jeder Wahl rückt jede Bindung ein Viertel des Abstands auf ihr Ziel zu. Die stärkste Partei der
    Gruppe bekommt die Obergrenze, eine Partei mit halb so vielen Stimmen die Hälfte. Wer eine gemeinsame Liste wählt, zählt bei
    allen Parteien der Liste. Ü: je Milieu statt je Milieu und Anteil, die Obergrenze je Anteil steckt schon in cap."""
    global VG, PAARE
    R = M.R; liste_von = {p: L for L, ps in listen.items() for p in ps}
    neu_paare, neu_vg = [], []
    vg = dict(zip(PAARE, VG))
    fl_neu = {}
    for m in MIL:
        nf = len(M.D["fluegel"][m])
        if R.get("share_PF") is not None and R["share_PF"].shape[1] >= nf and "zelle" not in _os_aus():
            # Bindung je Gruppe und Flügel (Folgeauftrag zu v7, Punkt 2, Entscheidung offen, Doc Parteiidentifikation „für jede Gruppe
            # aus Milieu und Anteil getrennt“). In jeder Zelle bekommt die dort stärkste Partei die Obergrenze als Ziel, eine mit halb
            # so vielen Stimmen die Hälfte. Vorher (Ü) ein Wert je Milieu
            ps_ = PARTEIEN[:R["share_PF"].shape[2]]; lv = [liste_von.get(p, p) for p in ps_]
            gl = np.array([[1.0 if lv[i] == lv[j] else 0.0 for i in range(len(ps_))] for j in range(len(ps_))])
            sh = np.array([R["share_PF"][GRUPPEN.index((m, a)), :nf, :] for a in ANT])   # (3, F, P)
            # Entscheidung von Pascal vom 6. Dezember 2026 (zu Bericht v8). Stimmen für eine gemeinsame Liste stärken nur die Bindung an
            # den Partner, den der Wähler auf der Liste nimmt (das Modell kennt den Anteil je Partner). Vorher zählten sie bei allen
            # Partnern, die Liste war dann in jeder Zelle die stärkste und drückte das Ziel aller anderen Parteien
            anr = (sh @ gl.T) if "liste_alle" in _os_aus() else sh; top = anr.max(-1)
            _lg = not PARTNER_EIGEN and "liste_gleich" not in (os.environ.get("KT_AUS") or "").split(",")   # 277 (FU), Messschalter KT_AUS=liste_gleich
            for j, p in enumerate(ps_):
                ziel = np.where(top > 0, anr[:, :, j] / np.where(top > 0, top, 1.0), 0.0)
                if _lg and gl[j].sum() > 1:
                    # 277 (FU, Entscheidung von Pascal vom 12. Dezember 2026, setzt die Startbindung aus dem Doc fort). Partner einer gemeinsamen Liste bekommen das Ziel ihres stärksten
                    # Partners in der Zelle, wie die Startbindung nach dem Doc („dieselbe Bindung wie der stärkste von ihnen“). Das Maß der
                    # übrigen Parteien bleibt die stärkste Partei, nicht die Liste (Entscheidung vom 6. Dezember 2026 bleibt dort)
                    _bs = anr[:, :, gl[j] > 0].max(-1)
                    ziel = np.where(top > 0, _bs / np.where(top > 0, top, 1.0), 0.0)
                if p in ohne_sitz: ziel = np.zeros_like(ziel)
                if BIND_START_ZIEL:
                    # Vorschlag zu Punkt 2 (Folgeauftrag zu v57, Frage FDI, Schalter KT_AN=bindung_start_ziel). Die Bilanz misst die
                    # Wahl gegen die Startwahl. An der ersten Wahl (2015) wird je Zelle das Verhältnis Startbindung zu Ziel gemerkt, an
                    # jeder späteren Wahl wird das Ziel damit gewichtet. Wählt eine Zelle wie 2015, bleibt die Bindung, wie sie ist
                    if (m, p) in vg and (m, p) not in _ZIEL0 and not _ZIEL0_FERTIG[0]:
                        _ZIEL0[(m, p)] = np.where(ziel > 0.02, fl_werte(m, p) / np.where(ziel > 0.02, ziel, 1.0), 1.0)
                    if (m, p) in _ZIEL0: ziel = np.clip(ziel * _ZIEL0[(m, p)], 0.0, 1.0)
                k = 0.5 if BINDUNG_SCHNELL.get((m, p), 0) > 0 else 0.25
                if (m, p) not in vg:
                    if ziel.max() < 0.02: continue
                    fl_neu[(m, p)] = np.where(top > 0, k * ziel, 0.0)
                else:
                    alt = fl_werte(m, p); fl_neu[(m, p)] = np.where(top > 0, alt + k * (ziel - alt), alt)
            continue
        st = {}
        for g, (mm, a) in enumerate(GRUPPEN):
            if mm != m: continue
            x = M.D["anteile"][m][a] * M.D["beteiligung"][m][a]
            for j, p in enumerate(PARTEIEN[:R["share_P"].shape[1]]): st[p] = st.get(p, 0.0) + x * float(R["share_P"][g, j])   # neue Partei vor dem Modelllauf
        lst = {}
        for p, v in st.items(): lst[liste_von.get(p, p)] = lst.get(liste_von.get(p, p), 0.0) + v
        anrechnung = {p: lst[liste_von.get(p, p)] for p in st}
        top = max(anrechnung.values()) if anrechnung else 0.0
        if top <= 0: continue
        for p, v in anrechnung.items():
            ziel = 0.0 if p in ohne_sitz else v / top   # Stimmen für eine gescheiterte Liste binden nicht
            alt = vg.get((m, p))
            k = 0.5 if BINDUNG_SCHNELL.get((m, p), 0) > 0 else 0.25   # v338 (Lücke 103) unvertretenes Milieu, die ersten zwei Wahlen die Hälfte
            if alt is None:
                if ziel < 0.02: continue
                neu_paare.append((m, p)); neu_vg.append(k * ziel)
            else: vg[(m, p)] = alt + k * (ziel - alt)
    _ZIEL0_FERTIG[0] = True
    for key in list(BINDUNG_SCHNELL):
        BINDUNG_SCHNELL[key] -= 1
        if BINDUNG_SCHNELL[key] <= 0: del BINDUNG_SCHNELL[key]
    PAARE = list(vg.keys()) + neu_paare; VG = np.array(list(vg.values()) + neu_vg, float)
    globals()["PAARE"] = PAARE; globals()["VG"] = VG
    for (m, p), w in fl_neu.items(): fl_setzen(m, p, w)

# 171 (BZ, von Pascal entschieden am 7. Dezember 2026). Was vor dem Start geschah und eine Partei bewegte, steht als Altlast in den
# Startdaten und ist kein Startbonus. Der Wert der Altlast ist der Abzug, mit dem die Partei 2015 ihr Ergebnis trifft (S, geeicht),
# er klingt mit der Zeit ab wie jede Wirkung eines Skandals (Halbwertszeit ein Jahr) und halbiert sich nicht zusätzlich mit der Wahl.
# (Ü) Yisrael Beiteinu, Korruptionsfall vom 24. Dezember 2014 (Kirshenbaum, Misezhnikov), in den Umfragen von 10,7 auf 5,5 Sitze.
# Shas, Abspaltung Yishais (Yachad, 15. Dezember 2014), Video von Rabbi Ovadia Yosef gegen Deri (22. Dezember) und Deris Rücktritt
# (29. Dezember, vom Rat abgelehnt), in den Umfragen bis auf 5 Sitze. Schalter KT_AUS=startlast
STARTLAST = {"Yisrael Beiteinu": "Korruptionsfall vom 24. Dezember 2014", "Shas": "Abspaltung Yishais, Video und Rücktritt Deris im Dezember 2014"}
# Frage DJ (Vorschlag, Entscheidung offen, Standard aus, KT_AN=rest_wahl). Zwei Ausgangswerte sind kein Rest der Stimmung im Wahlkampf
# und klingen deshalb nicht mit der Zeit ab, sie halbieren sich mit jeder Knessetwahl (Regel aus v337). Shas, die Ursache der Altlast
# lebt im Spiel weiter (Yachad hält die Wähler Yishais, klingt der Abzug ab, holt Shas dafür Wähler des Likud). Kulanu, zum Start
# vier Monate alt, der Abzug steht für das, was das Modell an einer neuen Partei nicht erklärt. Gemessen v198 gegen echte Umfragen
# (2. Halbjahr 2018, 24 Läufe ohne Wahl), Shas 10,2 Sitze (echt 4), Kulanu 10,0 (echt 6), Likud 22,7 (echt 32)
REST_WAHL = {"Shas", "Kulanu", "Yachad"} if "rest_wahl" in (os.environ.get("KT_AN") or "").split(",") else set()
# Dazu (Frage DJ, derselbe Schalter). Eine Partei, die zum Start jünger als ein Jahr ist, trägt wie jede neue Partei den Rest ihres
# Neuheitsbonus (Bekanntheit und Ansehen des Gründers, Halbwertszeit NEU_HALB). Er steckt im geeichten Ausgangswert und klingt ab,
# der Abzug dahinter bleibt. (Ü) Kulanu, gegründet am 27. November 2014, Yachad am 15. Dezember 2014. Erwartung im Doc (Abschluss),
# Absturz von Kulanu bis April 2019 (echt 7,5 auf 3,5 %, in Umfragen ab 2016 6 bis 7 Sitze)
NEU_START = {"Kulanu": 110, "Yachad": 92}   # Alter in Tagen am Wahltag, 17. März 2015
# 353 (FBV, Folgeauftrag zu v46, Pascal 16. Dezember 2026). Parteien, die zur Startwahl selbst neu waren (Kulanu, gegründet November 2014,
# Yachad, Dezember 2014), gelten als neue Parteien der Wahl 2015. Der Teil ihres Ausgangswerts, der Neuheitsbonus ist (Bonus des Chefs,
# abgeklungen auf das Alter am Wahltag), klingt nach der Startwahl mit der Halbwertszeit des Neuheitsbonus ab wie bei jeder neuen Partei,
# der Rest wie jeder Ausgangswert. Anders als rest_wahl (Frage DJ) bleibt der Rest nicht stehen. Schalter KT_AN=start_neu
START_NEU = "start_neu" in (os.environ.get("KT_AN") or "").split(",")
NEU_START_GESETZT = [False]
def ausgangswert_halbieren():
    """v337 (Lücke 2) Der Ausgangswert halbiert sich mit jeder Knessetwahl. 171, eine Altlast aus den Startdaten nicht."""
    frei = (set() if "startlast" in _os_aus() else set(STARTLAST)) - REST_WAHL
    for k in PARTEI_ASC:
        if k not in frei and k not in AUS_PARTEIEN: PARTEI_ASC[k] *= 0.5
    for k in ASC_START:
        if k not in frei: ASC_START[k] *= 0.5
    for k in START_VERSATZ: START_VERSATZ[k] *= 0.5

ASC_HALB_JAHRE = 1.0   # (S) Halbwertszeit des Ausgangswerts in Jahren
def ausgangswert_zeit(wochen=1.0):
    """Folgeauftrag zu v9, Punkt 8 (Vorschlag, Entscheidung offen). Der Ausgangswert ist der Rest der Startwahl, den das Modell nicht
    erklärt (Stimmung und Sammlung der Wähler im Wahlkampf). Er klingt nach der Startwahl mit der Zeit ab, Halbwertszeit ein Jahr (S),
    statt sich erst mit der nächsten Wahl zu halbieren. Vorbild, die Zionistische Union fiel in den Umfragen binnen eines Jahres nach
    der Wahl 2015 von 24 auf etwa 15 Sitze und blieb dort, ohne dass eine Wahl dazwischen lag."""
    f = 0.5 ** (wochen / 52.0 / ASC_HALB_JAHRE)
    for d in (PARTEI_ASC, ASC_START, START_VERSATZ):
        for k in d:
            if k not in REST_WAHL and not (d is PARTEI_ASC and k in AUS_PARTEIEN): d[k] *= f   # 221 eine ruhende Partei kommt mit der Zeit nicht zurück
    if (REST_WAHL or START_NEU) and not NEU_START_GESETZT[0]:
        NEU_START_GESETZT[0] = True
        for k, tage in NEU_START.items():
            c = CHEF_BEIM_START.get(k)
            if (k in REST_WAHL or START_NEU) and k in PARTEI_ASC and c:
                nb = neuheitsbonus(c[1], c[2], c[0]) * 0.5 ** (tage / 365.0 / NEU_HALB)
                if nb > 0: NEU_REST[k] = nb
    for k in list(NEU_SOG):   # 350
        if k not in PARTEIEN: NEU_SOG.pop(k); continue
        NEU_SOG[k]["schnell"] *= 0.5 ** (wochen / NEU_SCHNELL_HALB); NEU_SOG[k]["rest"] *= f
    if NEU_REST:
        # der Neuheitsbonus klingt mit seiner eigenen Halbwertszeit ab (im Standard dieselbe, dann ändert sich nichts)
        fn = 0.5 ** (wochen / 52.0 / NEU_HALB)
        for k in list(NEU_REST):
            if k not in PARTEI_ASC: NEU_REST.pop(k); continue
            if k in AUS_PARTEIEN: NEU_REST[k] *= fn; continue   # eine ruhende Partei steht fest auf ihrem Wert, sonst weicht ein geladener Spielstand ab
            if k in REST_WAHL: PARTEI_ASC[k] += NEU_REST[k] * (fn - 1.0)   # Frage DJ, der Rest dahinter bleibt
            elif fn != f: PARTEI_ASC[k] += NEU_REST[k] * (fn - f)
            NEU_REST[k] *= fn

_alt_setze_listen = setze_listen
def setze_listen(listen):
    if len(P_LISTE) != len(PARTEIEN) or _mm.P_LISTE is not P_LISTE:
        _mm.P_LISTE = np.zeros(len(PARTEIEN), int); globals()["P_LISTE"] = _mm.P_LISTE
    global ASC_AKTUELL, ZUSATZ
    ASC_AKTUELL = _alt_setze_listen(listen)
    if ZUSATZ is not None and ZUSATZ.shape[1] != len(PARTEIEN): globals()["ZUSATZ_ALT"] = ZUSATZ; ZUSATZ = None   # ZUSATZ_ALT nur für 350
    return ASC_AKTUELL

# Eichung des Starts 2015. Sie stand früher weiter oben im Modul und lief deshalb ohne die Teilung ähnlicher Parteien, die erst
# danach definiert wurde. Die Startwahl lag so ohne Spiel bei Yesh Atid, Meretz und Yachad je etwa einen halben Punkt zu tief
_rel_setzen()

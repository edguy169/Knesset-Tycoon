"""FAE c (Folgeauftrag zu v35). Stufen je Paar aus der Sondierung (koalieren, tolerieren lassen, nichts) für die Vereinte Liste und für
Ra'am getrennt. Ra'am wird mit der Probe aus 294 aus der Liste gelöst, mit 4 Sitzen (die Liste behält den Rest) und der
Wählermischung von Ra'am selbst. Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/sondierung_stufen2.py Startwert Jahr Monat
Mit STUFEN_LISTE_MAX=1 gilt 297 erst am Stichtag (gleicher Verlauf, Vergleich vorher und nachher)."""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, regierung as RG
_V = RG._V; A = sys.modules["abgeleitet"]
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum < datetime.date(int(sys.argv[2]), int(sys.argv[3]), 1): spiel.woche(s)
sitze = s.umfragen[-1][1]
if os.environ.get("STUFEN_LISTE_MAX"): _V.LISTE_MAX = True   # erst am Stichtag, damit der Verlauf gleich bleibt
if os.environ.get("STUFEN_F"):   # Faktor auf den Ärger erst am Stichtag (wie KT_AERGER_F)
    from kern import milieus as _MI; _V.PAR["ALPHA"] *= float(os.environ["STUFEN_F"]); _MI.AERGER_STUFE *= float(os.environ["STUFEN_F"])
def tabelle(titel, probe=None):
    alt = sys.argv; sv = dict(_V.SITZE); kv = dict(_V.KANDIDAT)
    sys.argv = ["vtest.py", "1"] + RG.REGELN + ["--toleranz", "--minderheit_immer"]
    try:
        for f in _V.F: _V.SITZE[f] = 0
        for L, n in sitze.items():
            f = RG.FRAKTION_DER_LISTE.get(L)
            if f and f in _V.HAUPT: _V.SITZE[f] = _V.SITZE.get(f, 0) + n
        if probe:
            fp, alt_f = probe
            n = min(4, _V.SITZE.get(alt_f, 0)); _V.SITZE[fp] = n; _V.SITZE[alt_f] -= n
            m = A.WZ.get("M:Ra'am")
            if m: A.WZ[_V.FRAKTIONEN[fp][2]] = m
        top = sorted((f for f in _V.F if _V.SITZE.get(f, 0)), key=lambda f: -_V.SITZE[f])[:2]
        _V.KANDIDAT.clear(); _V.KANDIDAT.update({f: f for f in top}); _V.lager_neu(); _V._MARKS = None; _V._ANG.clear(); _V._MIN.clear(); _V._BWC[0] = {}
        _V._AQ.clear(); _V._BWK[0] = None
        marks = _V.sondierung()
        mit = [f for f in _V.F if _V.SITZE.get(f, 0)]
        stufe = {}
        for c, mk in marks.items():
            P, T = _V.teile(c)
            for f, (ok, w) in mk.items():
                f0 = f.lstrip("~")
                if not ok: continue
                for x in P:
                    if x != f0: stufe[(f0, x)] = "koalieren"
                for x in T:
                    if x != f0 and stufe.get((f0, x)) != "koalieren": stufe[(f0, x)] = "tolerieren lassen"
        ziele = [probe[0], probe[1]] if probe else ["VL"]
        print(titel, s.datum, "Sitze", {f: _V.SITZE[f] for f in mit}, "Kandidaten", top)
        for g in ziele:
            if g not in mit: continue
            print("Partner", g, "Sitze", _V.SITZE[g])
            print("   | Fraktion | Beziehungswert | Ärger der Wähler in Sitzen | Stufe aus Sicht der Fraktion | Stufe aus Sicht von", g, "|")
            for f in mit:
                if f == g: continue
                print(f"   | {f} | {round(_V.BW.get((f, g), 0))} | {_V.aerger_sitze(f, [g]):.2f} | {stufe.get((f, g), 'nichts')} | {stufe.get((g, f), 'nichts')} |")
    finally:
        _V.SITZE.clear(); _V.SITZE.update(sv); _V.KANDIDAT.clear(); _V.KANDIDAT.update(kv); sys.argv = alt; _V._AQ.clear()
tabelle("Vereinte Liste")
if "VL" in _V.F and "Ra'am" in (_V.MITGLIEDER.get("VL") or []):
    with RG.probe_fraktion("Ra'am", "VL") as fp:
        tabelle("Ra'am getrennt", (fp, "VL"))

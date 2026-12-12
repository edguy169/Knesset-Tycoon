"""R1 c (Folgeauftrag zu v34). Stufen je Paar aus der Sondierung (koalieren, tolerieren lassen, nichts) mit den Sitzen der letzten Umfrage
an einem Stichtag. Koalieren, f sagt in einer Option mit x als Partner ja. Tolerieren lassen, f sagt nur in Optionen mit x als Tolerierer
ja. Sonst nichts. Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/sondierung_stufen.py Startwert Jahr Monat [Fraktion ...]"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, regierung as RG
_V = RG._V
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum < datetime.date(int(sys.argv[2]), int(sys.argv[3]), 1): spiel.woche(s)
ziel = sys.argv[4:] or None
sitze = s.umfragen[-1][1]
sv = dict(_V.SITZE); kv = dict(_V.KANDIDAT); alt = sys.argv
sys.argv = ["vtest.py", "1"] + RG.REGELN + ["--toleranz", "--minderheit_immer"]
for f in _V.F: _V.SITZE[f] = 0
for L, n in sitze.items():
    f = RG.FRAKTION_DER_LISTE.get(L)
    if f and f in _V.HAUPT: _V.SITZE[f] = _V.SITZE.get(f, 0) + n
top = sorted((f for f in _V.F if _V.SITZE.get(f, 0)), key=lambda f: -_V.SITZE[f])[:2]
_V.KANDIDAT.clear(); _V.KANDIDAT.update({f: f for f in top}); _V.lager_neu(); _V._MARKS = None; _V._ANG.clear(); _V._MIN.clear(); _V._BWC[0] = {}
marks = _V.sondierung()
print(s.datum, "Umfrage", {L: n for L, n in sitze.items() if n}, "Kandidaten", top)
mit = [f for f in _V.F if _V.SITZE.get(f, 0)]
stufe = {}
for c, m in marks.items():
    P, T = _V.teile(c)
    for f, (ok, w) in m.items():
        f0 = f.lstrip("~")
        if not ok: continue
        for x in P:
            if x != f0: stufe[(f0, x)] = "koalieren"
        for x in T:
            if x != f0 and stufe.get((f0, x)) != "koalieren": stufe[(f0, x)] = "tolerieren lassen"
for g in (ziel or [f for f in mit if any(k in f for k in ("VL", "Ra'am", "Hadash", "Ta'al", "Balad", "Vereinte"))]):
    if g not in mit: continue
    print("Partner", g, "Sitze", _V.SITZE[g])
    print("   | Fraktion | Beziehungswert zu", g, "| Stufe aus Sicht der Fraktion | Stufe aus Sicht von", g, "|")
    for f in mit:
        if f == g: continue
        print(f"   | {f} | {round(_V.BW.get((f, g), 0))} | {stufe.get((f, g), 'nichts')} | {stufe.get((g, f), 'nichts')} |")
sys.argv = alt

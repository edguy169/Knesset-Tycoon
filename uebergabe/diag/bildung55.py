"""Folgeauftrag zu v55, Punkt 2 a. Regierungsbildung 2015 wie test_spiel_2015 (ohne Zufall am Wahltag), je Bildung Sitze, eigene Umfrage
jeder Fraktion nach der Wahl (UMFRAGE_SITZE), Markierungen der Sondierung für die Optionen mit Likud und das Ergebnis.
Aufruf (Stand-Ordner): PYTHONHASHSEED=0 KT_AUS=wahltag python3 uebergabe/diag/bildung55.py LAUF"""
import sys, os; sys.path.insert(0, ".")
import kern.regierung as RG
V = RG._V; bOrig = RG.bilden; n = [0]
def bilden2(seed, s=None):
    if s is None or s.datum.year > 2015: return bOrig(seed, s)
    n[0] += 1; alt = sys.argv; sys.argv = ["vtest.py", "1"] + RG.REGELN
    try:
        RG._bewertung(s)
        print(f"== Bildung {n[0]} {s.datum} Sitze", {f: V.SITZE[f] for f in V.F if V.SITZE.get(f)}, "Umfrage", {f: V.UMFRAGE_SITZE.get(f) for f in V.F if V.SITZE.get(f)}, flush=True)
        V._MARKS = None; V._ANG.clear(); V._BWC[0] = {}
        marks = V.sondierung()
        for c, m in sorted(marks.items(), key=lambda x: -sum(1 for v in x[1].values() if v[0])):
            if "Likud" not in c: continue
            print("   Option", "+".join(c), {f: (ok, round(float(w), 1) if isinstance(w, (int, float)) else str(w)[:50]) for f, (ok, w) in m.items()}, flush=True)
    except Exception as e: print("   Fehler", repr(e), flush=True)
    finally: sys.argv = alt; V._MARKS = None; V._ANG.clear()
    r = bOrig(seed, s); print("   Ergebnis", {k: r.get(k) for k in ("combo", "tolerierer", "versuch", "kopf")}, flush=True); return r
RG.bilden = bilden2
from kern import spiel
if hasattr(spiel, "regierung"): spiel.regierung.bilden = bilden2
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum.year == 2015 and s.datum.month < 6: spiel.woche(s)
print("Koalition", s.regierung["koalition"])

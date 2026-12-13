"""FAE. Je Milieu der Wähler einer Fraktion die Stufen Abneigung gegen jeden Partner (Identität und Sache getrennt), zu Spielbeginn
2015 oder an einem Datum. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/aerger_milieus.py "Fraktion" "Partner1,..." [Startwert Jahr Monat]"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, regierung as RG, milieus as MI
V = RG._V; A = sys.modules["abgeleitet"]
s = spiel.neues_spiel(int(sys.argv[3]) if len(sys.argv) > 3 else 0)
if len(sys.argv) > 4:
    while s.datum < datetime.date(int(sys.argv[4]), int(sys.argv[5]), 1): spiel.woche(s)
def fr(t): return next(f for f in V.F if V.SITZE.get(f) and (f == t or t in f))
f = fr(sys.argv[1]); zs = A.WZ[V.FRAKTIONEN[f][2]]
print(s.datum, f, "Wählermix", {m: round(x, 2) for m, x in zs.items() if x > 0.02})
for t in sys.argv[2].split(","):
    q = fr(t); zq = A.WZ.get(V.FRAKTIONEN[q][2]); pq = A.POS[V.HAUPT[q]]
    print(f" Partner {q} (Haupt {V.HAUPT[q]}, Position {dict((a, round(v)) for a, v in pq.items())})")
    for m, x in zs.items():
        if x <= 0.02: continue
        r = sum(zq.get(n, 0.0) * A.REL[m][n] for n in A.MIL)
        sach = {a: round(lvl * min(1.0, max(lo - pq[a], pq[a] - hi, 0.0) / 50), 2) for a, (lo, hi, lvl) in V.SPAN[m].items() if lvl and a in pq}
        spans = {a: (round(lo), round(hi), lvl) for a, (lo, hi, lvl) in V.SPAN[m].items() if lvl}
        print(f"   {m} ({x:.2f}) Identität {max(0, -r):.2f} (Verhältnis {r:.2f}), Sache {sach}, Spannen {spans}, Stufen {MI._stufen_gegen(m, q):.2f}")

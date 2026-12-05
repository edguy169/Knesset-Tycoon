"""Regierungen je Zeitraum mit und ohne eigene Mehrheit, mit Tolerierern, und wie lange sie halten. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/minderheiten.py Startwert..."""
import sys, os, datetime, collections, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, koalition as KO
out = []
for sw in map(int, sys.argv[1:]):
    s = spiel.neues_spiel(sw); alt = None; R = []
    while s.datum < datetime.date(2026, 12, 28):
        spiel.woche(s)
        k = tuple(s.regierung.get("koalition") or ())
        if k and not s.regierung.get("uebergang") and k != alt:
            sz = KO.sitze_f(s); R.append([str(s.datum), sum(sz.get(x, 0) for x in k), len(k), len(s.regierung.get("tolerierer") or ()), sum(sz.get(x, 0) for x in (s.regierung.get("tolerierer") or ()))])
        alt = k if not s.regierung.get("uebergang") else None
    out.append(R)
C = collections.Counter()
for R in out:
    for d, n, k, t, tn in R:
        per = "2015-2018" if d < "2019" else "2019-2022" if d < "2023" else "2023-2026"
        C[(per, "Mehrheit" if n >= 61 else "Minderheit mit Tolerierern" if t else "Minderheit ohne Tolerierer")] += 1
for k, v in sorted(C.items()): print(k, v)

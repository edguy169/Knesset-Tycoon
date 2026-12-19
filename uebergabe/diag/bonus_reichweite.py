"""Folgeauftrag zu v55, Punkt 3, Lücke Duell. Woche vor der ersten Knessetwahl ab 2019. Je Milieu und Lage, für welchen Anteil der Wähler
die Liste der Partei Gantz den Bonus für das Amt bekommen kann (Vorauswahl ok_any und Verhältnis zum Milieu ab 0, wie in waehler.py),
Gewicht des Bonus je Lage (359) und Bonus, Knappheit. Nur lesen.
Aufruf (Stand-Ordner): PYTHONHASHSEED=0 python3 uebergabe/diag/bonus_reichweite.py LAUF"""
import os, sys, datetime, copy; sys.path.insert(0, os.getcwd())
import numpy as np
from kern import spiel, waehler as W
s = spiel.neues_spiel(int(sys.argv[1]) + int(os.environ.get("KT_SAAT_VERSATZ") or 0))
while s.datum < datetime.date(2023, 1, 1):
    spiel.woche(s); t = s.termine.get("knesset")
    if s.datum >= datetime.date(2019, 1, 1) and t and 0 < (t - s.datum).days <= 7: break
_R = copy.deepcopy(getattr(W.M, "R", None)); W.anteile_land(); V = W.V; W.M.R = _R
P = list(W.PARTEIEN); j = next((i for i, p in enumerate(P) if "Partei Gantz" in str(p)), None)
print("##", s.datum, "Liste", P[j] if j is not None else None, "Bonus", round(W.AMT_BETA, 2), "Knappheit", round(W.AMT_KNAPP[0], 2), "Führende", list(getattr(W, "AMT_FUEHR", [])))
if j is not None:
    for i, (m, a) in enumerate(W.GRUPPEN):
        if m not in ("Säkulares Zentrum", "Traditionelle", "Säkulare Peripherie", "Russischsprachige"): continue
        ok = V["ok_any"][i, j]; rel = V["rel"][i, j]
        print(f"## {m} | {a} | Vorauswahl {float(np.mean(ok)) if hasattr(ok, '__len__') else float(ok):.2f} | Verhältnis {float(np.mean(rel)) if hasattr(rel, '__len__') else float(rel):.2f} | Gewicht {float(W._AMT_CW[i]):.2f}")

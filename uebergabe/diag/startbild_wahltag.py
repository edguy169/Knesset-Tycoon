"""Folgeauftrag zu v22, BK. Was erklärt das Modell am Wahltag 2015 selbst. Läuft bis zur Woche vor der Startwahl (Wahlkampf, Laune,
Bonus für das Amt sind dann wie am Wahltag) und rechnet die Stimmen je Liste einmal wie im Spiel und einmal ohne jeden Ausgangswert
(Wert der Liste und Versatz je Partei null). Mittel über die Startwerte. Aufruf: python3 uebergabe/diag/startbild_wahltag.py [Läufe=4]"""
import sys, os, datetime; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np
from kern import spiel, waehler as W, modell as MM
N = int(sys.argv[1]) if len(sys.argv) > 1 else 4; mit = {}; ohne = {}
for sd in range(N):
    s = spiel.neues_spiel(sd)
    while s.datum < datetime.date(2015, 3, 9): spiel.woche(s)
    a, _ = W.anteile_land(); v = dict(W.ASC_VERSATZ)
    for p in list(W.ASC_VERSATZ): W.ASC_VERSATZ[p] = 0.0
    b, _ = W.anteile_land(asc={L: 0.0 for L in W.LN}); W.ASC_VERSATZ.update(v)
    for L in W.LN: mit[L] = mit.get(L, 0.0) + 100 * float(a[L]) / N; ohne[L] = ohne.get(L, 0.0) + 100 * float(b[L]) / N
_t = sum(MM.ECHT_STIMMEN.values())
print(f"{'':22}" + " ".join(f"{L[:7]:>7}" for L in mit))
print(f"{'echt':22}" + " ".join(f"{100 * MM.ECHT_STIMMEN.get(L, 0) / _t:7.1f}" for L in mit))
print(f"{'Spiel':22}" + " ".join(f"{mit[L]:7.1f}" for L in mit))
print(f"{'ohne Ausgangswert':22}" + " ".join(f"{ohne[L]:7.1f}" for L in mit))
ML = ("Zionistische Union", "Yesh Atid", "Meretz")
print("Mitte-links echt", round(sum(100 * MM.ECHT_STIMMEN[L] / _t for L in ML), 1), "ohne Ausgangswert", round(sum(ohne.get(L, 0) for L in ML), 1), "| Summe der Abweichungen ohne Ausgangswert", round(sum(abs(ohne[L] - 100 * MM.ECHT_STIMMEN.get(L, 0) / _t) for L in mit), 1))

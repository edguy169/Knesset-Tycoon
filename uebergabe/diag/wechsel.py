"""Parteiwechsel und Austritte bis April 2019. Je Fall, ob der Politiker selbst hätte gründen können (Politikerwert) und was eine
eigene Partei ihm wert wäre. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/wechsel.py Startwert"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, politiker as PO
s = spiel.neues_spiel(int(sys.argv[1])); alt = s.melde; F = []
def melde(t, *a, **k):
    if " wechselt von " in t or " tritt aus " in t or " gründet " in t:
        n = t.split(" wechselt von ")[0].split(" tritt aus ")[0].split(" gründet ")[0]
        p = next((x for x in s.politiker if x["name"] == n), None)
        if p: F.append((str(s.datum), t[:70], p["typ"], p["bek"], round(p["bel"]), bool(PO.kann_gruenden(p)), round(PO.gruend_wert(p))))
    return alt(t, *a, **k)
s.melde = melde
while s.datum < datetime.date(2019, 4, 1): spiel.woche(s)
for f in F: print(f)

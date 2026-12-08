"""Messskript zu CK (8. Dezember 2026). Bindung der Arbeitspartei, von Hatnua, Yesh Atid und Meretz je Milieu vor und nach der Wahl 2015 und
Mitte 2019, dazu Ausgangswert und Anteil je Milieu. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/awoda_bindung.py LAUF"""
import sys, datetime; sys.path.insert(0, ".")
import numpy as np
from kern import spiel, waehler as W
seed = int(sys.argv[1]); s = spiel.neues_spiel(seed)
PS = ("Awoda", "Hatnua", "Yesh Atid", "Meretz", "Likud", "Partei Gantz")
def zeig(tag):
    a, _ = W.anteile_land(); sp = np.array(W.M.R["share_P"])
    print("##", seed, tag, s.datum, "| Ausgangswert", {p: round(W.PARTEI_ASC.get(p, 0), 2) for p in PS if p in W.PARTEIEN}, "| Land %", {p: round(100 * sum(v for L, v in a.items() if p in (getattr(s, "listen", None) or W._START_LISTEN).get(L, [L])), 1) for p in ("Awoda", "Yesh Atid", "Partei Gantz", "Likud") if p in W.PARTEIEN})
    for m in ("Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle", "Russischsprachige"):
        print("    %-20s Bindung" % m, {p: round(float(W.bindung_menge(m, p)), 2) for p in PS if p in W.PARTEIEN and (m, p) in W.PAARE},
              "| Anteil prag %", {p: round(100 * float(sp[W.GRUPPEN.index((m, "prag")), W.PARTEIEN.index(p)]), 1) for p in PS if p in W.PARTEIEN})
zeig("Start")
while s.datum < datetime.date(2015, 4, 13): spiel.woche(s)
zeig("nach der Wahl 2015")
while s.datum < datetime.date(2017, 6, 5): spiel.woche(s)
zeig("Mitte 2017")
while s.datum < datetime.date(2019, 6, 3): spiel.woche(s)
zeig("Mitte 2019")

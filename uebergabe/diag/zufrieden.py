"""Zufriedenheit der Koalitionspartner verfolgen. Zeigt jede Woche mit einer Änderung ab 4 Punkten samt den Meldungen der Woche.
Aufruf: python3 uebergabe/diag/zufrieden.py Startwert bis"""
import sys, os, datetime; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel
sd = int(sys.argv[1]); bis = datetime.date(*map(int, sys.argv[2].split("-")))
s = spiel.neues_spiel(sd); alt = {}; n = 0
while s.datum < bis:
    spiel.woche(s)
    z = dict(getattr(s, "zufrieden", {}) or {})
    d = {q: z[q] - alt[q] for q in z if q in alt and abs(z[q] - alt[q]) >= 4}
    neu = [x[1][:150] for x in s.chronik[n:] if not any(k in x[1] for k in ("Kommunal", "PR-Aktion", "Stadtrat", "Bürgermeister", "Rat ", "tritt aus", "wirbt"))]; n = len(s.chronik)
    if d or any(k in " ".join(neu) for k in ("Regierung ", "wirft", "verlässt", "Neuwahl")):
        print(s.datum, " ".join(f"{q} {z[q]:.0f}({d[q]:+.0f})" if q in d else f"{q} {z[q]:.0f}" for q in z))
        for x in neu[:7]: print("     ", x)
    alt = z

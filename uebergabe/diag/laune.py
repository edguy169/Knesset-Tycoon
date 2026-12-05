"""Teile der Laune (Zusatz im Nutzen) für eine Partei an einem Stichtag. Aufruf: python3 uebergabe/diag/laune.py Startwert Datum Partei"""
import sys, os, datetime; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np
from kern import spiel, waehler as W, milieus as MI, themen as TH
sd = int(sys.argv[1]); bis = datetime.date(*map(int, sys.argv[2].split("-"))); P = sys.argv[3]
s = spiel.neues_spiel(sd)
while s.datum < bis: spiel.woche(s)
j = W.PARTEIEN.index(P); L = MI.laune(s)
ka = MI.koalitionsaerger(s); th = TH.nutzen(s); rp = MI.regionales_personal(s); Z = W.ZUSATZ
print("Koalition", s.regierung.get("koalition"), "Themen", [t[0] for t in s.themen])
for g, (m, a) in enumerate(W.GRUPPEN):
    if m in ("Traditionelle", "Säkulare Peripherie", "Nationalreligiöse", "Säkulares Zentrum"):
        print(f"{m[:14]:14} {a:5} Laune {L.get((m, a), 0):6.1f}  Zusatz {Z[g, j]:+.2f} = Koalitionsärger {ka[g, j]:+.2f} Themen {th[g, j]:+.2f} Personal {rp[g, j]:+.2f} Rest {Z[g, j] - ka[g, j] - th[g, j] - rp[g, j]:+.2f}")
print("Reize", [(r[0][:6], round(r[1], 1), r[2]) for r in s.reize if abs(r[1]) >= 3][:14])

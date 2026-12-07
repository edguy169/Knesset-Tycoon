"""Chefwechsel je Lauf. Aufruf: python3 uebergabe/diag/chefwahl.py Startwert Jahr [Partei,Partei]. Schreibt die Meldungen zu Vorsitz,
Rat, Satzung und Bürgermeisteramt und am Ende die Chefs der genannten Parteien."""
import sys, os, time, datetime; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel, politiker as PO
sd = int(sys.argv[1]); bis = datetime.date(int(sys.argv[2]), 1, 1); PS = (sys.argv[3] if len(sys.argv) > 3 else "Ra'am,Shas,UTJ,Awoda,Likud,Otzma,Meretz").split(",")
s = spiel.neues_spiel(sd); stand = {}
while s.datum < bis:
    spiel.woche(s)
    if s.datum.month == 4 and s.datum.day <= 7: stand[s.datum.year] = {p: (PO.chef(s, p) or {}).get("name") for p in PS}
for d, x in s.chronik:
    if any(k in x for k in ("wird Chef", "stürzt", "Rat setzt", "Satzung", "Bürgermeisteramt", "fordert", "tritt nach der Niederlage")): print(sd, d, x[:170])
for j, c in stand.items(): print(sd, "CHEFS", j, " | ".join(f"{p} {str(n).split()[-1] if n and not n.startswith(('Bürgermeister', 'Neu', 'Bedarf', 'Quer')) else n}" for p, n in c.items()))
for h in getattr(s, "herausf_log", []): print(sd, "WAHL", *h)

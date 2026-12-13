"""FAG. Ressorts der ersten Regierung 2015 in einem Lauf. Aufruf: PYTHONHASHSEED=0 [KT_AN=...] python3 uebergabe/diag/verteilung_2015.py Startwert"""
import sys, os, datetime, collections
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum < datetime.date(2015, 4, 1) or not (s.regierung.get("ressorts")): spiel.woche(s)
r = s.regierung.get("ressorts") or {}
je = collections.defaultdict(list)
for k, v in r.items():
    if not str(k).startswith("_"): je[v].append(k)
print(s.datum, s.regierung.get("koalition"))
for p, l in je.items(): print(" ", p, sorted(l))

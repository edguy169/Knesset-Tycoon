import sys, datetime; sys.path.insert(0, ".")
from kern import spiel
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum < datetime.date(int(sys.argv[2]), int(sys.argv[3]), 1): spiel.woche(s)
print(type(s.chronik[0]), s.chronik[:2])
for e in s.chronik:
    t = str(e)
    if "Knessetwahl" in t or "Vereinte" in t or "Ta'al" in t: print(t[:400])
print("listen", s.listen)

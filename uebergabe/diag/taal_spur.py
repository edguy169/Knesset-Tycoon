"""Spur der Listenverhandlung (Entscheidung 8, Bericht v34). Aus dem Spielordner: KT_DBG_LISTE=Ta'al PYTHONHASHSEED=0 python3 uebergabe/diag/taal_spur.py LAUF JAHR MONAT"""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum < datetime.date(int(sys.argv[2]), int(sys.argv[3]), 1): spiel.woche(s)
print(type(s.chronik[0]), s.chronik[:2])
for e in s.chronik:
    t = str(e)
    if "Knessetwahl" in t or "Vereinte" in t or "Ta'al" in t: print(t[:400])
print("listen", s.listen)

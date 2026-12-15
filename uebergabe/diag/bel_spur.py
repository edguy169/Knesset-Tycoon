"""Bekanntheit und Ansehen Netanyahus und der anderen Spitzenkandidaten je Quartal, mit den Änderungen am Ansehen aus der Chronik.
Aufruf (im Stand-Ordner) bel_spur.py LAUF [NAMEN]"""
import os, sys, datetime
sys.path.insert(0, os.getcwd())
from kern import spiel
s = spiel.neues_spiel(int(sys.argv[1]) + int(os.environ.get("KT_SAAT_VERSATZ") or 0))
namen = sys.argv[2:] or ["Benjamin Netanyahu", "Naftali Bennett", "Benny Gantz", "Yair Lapid", "Moshe Kahlon", "Avigdor Lieberman"]
def pol(n):
    for p in s.politiker if isinstance(s.politiker, list) else s.politiker.values():
        if p.get("name") == n: return p
q = None
while s.datum < datetime.date(2022, 12, 31):
    spiel.woche(s)
    k = (s.datum.year, (s.datum.month - 1) // 3)
    if k != q:
        q = k
        print(s.datum, " | ".join(f"{n.split()[-1]} {pol(n).get('bek', 0):.0f}/{pol(n).get('bel', 0):.0f}" if pol(n) else f"{n.split()[-1]} -" for n in namen), flush=True)

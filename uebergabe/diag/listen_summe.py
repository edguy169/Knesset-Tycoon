"""Zerlegt die Summe einer Liste beim Ereignis Listen in ihre Teile (Sitze, Amt, Spitze, Rest), für einen Lauf und eine Liste.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/listen_summe.py 2 Kulanu+Likud"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
sw = int(sys.argv[1]); ziel = sys.argv[2]; del sys.argv[1:]
from kern import spiel, listenereignis as LE
B = LE.B
s = spiel.neues_spiel(sw); alt = None
while s.datum < datetime.date(2023, 1, 1):
    spiel.woche(s)
    g = getattr(s, "listen_grund", None)
    if g is not alt and g and ziel in g and s.datum.year >= 2018:
        LE.einstellen(s, {p: v for p, v in s.listen_staerke.items() if v >= 0.3})
        L = tuple(sorted(ziel.split("+"), key=lambda x: -B.V[x])); K0 = B.K
        print("eigene Umfrage", sorted(((k, round(v, 1)) for k, v in s.listen_staerke.items()), key=lambda z: -z[1])[:6], "gleich B.V", all(abs(B.V[k] - s.listen_staerke[k]) < 1e-9 for k in B.V))
        print(s.datum, "Umfrage", {p: round(B.V[p], 1) for p in sorted(B.V, key=lambda x: -B.V[x])[:6]}, "Auslöser", g[ziel])
        for p in L:
            voll = B.summe(p, L, True, None, voll=True); teile = {}
            for name in ("SITZ", "MP", "SPITZE", "FRAKTION"):
                B.K = lambda k, d, n=name: 0 if k == n else K0(k, d)
                teile[name] = round(voll - B.summe(p, L, True, None, voll=True), 1)
            B.K = K0
            print(f"  {p:18s} Summe {voll:6.1f} nur Kosten {B.summe(p, L, True, None):6.1f}  Teile {teile}  Beziehung {[round(B.BW[(p, q)]) for q in L if q != p]}  Typ {B.CH[p]['typ']}")
        break
    alt = g

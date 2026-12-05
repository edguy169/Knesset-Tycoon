"""Wohin gehen die Wähler einer Partei, die nicht antritt. Stand Ende 2018, je kleiner Partei der Zuwachs der anderen in Punkten,
wenn sie fehlt. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/verzicht_gewinn.py Startwert"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W, listenereignis as LE, buendnis as BU
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum < datetime.date(2018, 12, 3): spiel.woche(s)
V0 = LE.partei_anteile(s)
for p in sorted(V0, key=lambda x: V0[x]):
    if not 0.5 <= V0[p] <= 6 or p in BU.RUHEND: continue
    alt = W.PARTEI_ASC.get(p, 0.0); W.PARTEI_ASC[p] = BU.AUS
    try: V1 = LE.partei_anteile(s)
    finally: W.PARTEI_ASC[p] = alt
    g = sorted(((round(V1.get(q, 0) - V0[q], 2), q) for q in V0 if q != p), reverse=True)[:4]
    print(f"{p:18s} {V0[p]:4.1f} %  wohin: {g}  Summe aller anderen {sum(V1.get(q, 0) - V0[q] for q in V0 if q != p):+.2f}")
LE.partei_anteile(s)

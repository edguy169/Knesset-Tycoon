"""Protokoll: welcher Beschluss bringt welcher Gruppe des Likud wie viel Groll (Befund 46)."""
import sys, os, datetime
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kern import spiel, politiker as PO
QUELLE = defaultdict(float); ZAHL = defaultdict(int); SPALT = []
orig = PO.entscheidung
def spy(s, g, vorher, dafuer):
    alt = dict(s.gruppen_groll); orig(s, g, vorher, dafuer)
    for k, v in s.gruppen_groll.items():
        d = v - alt.get(k, 0.0)
        if k[0] == "Likud" and d > 0.01: QUELLE[(g, k[1], k[2])] += d
    if "Likud" in dafuer: ZAHL[g] += 1
PO.entscheidung = spy
for sw in range(5):
    s = spiel.neues_spiel(sw)
    while s.datum < datetime.date(2019, 3, 1): spiel.woche(s)
    SPALT += [x for d, x in s.chronik if "spaltet" in x]
print("Beschlüsse mit Likud dafür (5 Läufe):", dict(sorted(ZAHL.items(), key=lambda x: -x[1])))
print("Groll je Gesetz und Gruppe, Summe über 5 Läufe:")
for (g, m, a), v in sorted(QUELLE.items(), key=lambda x: -x[1])[:25]: print(f"  {v:7.0f}  {g} | {m} {a}")
je_g = defaultdict(float)
for (g, m, a), v in QUELLE.items(): je_g[g] += v
print("Summe je Gesetz:", {g: round(v) for g, v in sorted(je_g.items(), key=lambda x: -x[1])})
print("Abspaltungen:", len(SPALT))

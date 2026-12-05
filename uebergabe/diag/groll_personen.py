"""Quellen des Grolls von Politikern (gegen Personen und gegen die eigene Partei) von 2015 bis Ende 2018. Zählt je Stelle im Code
Fälle und mittleren Wert, dazu den höchsten Stand je Politiker gegen den eigenen Chef plus Partei, gegen seine Schwelle für den
Austritt. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/groll_personen.py Startwert"""
import sys, os, datetime, collections, inspect
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, politiker as PO
Q = collections.defaultdict(list)
def wrap(name):
    alt = getattr(PO, name)
    def neu(p, gegen, wert):
        fr = inspect.stack()[1]; Q[(name, os.path.basename(fr.filename), fr.lineno)].append(wert); return alt(p, gegen, wert)
    setattr(PO, name, neu)
wrap("groll_person"); wrap("groll_partei")
s = spiel.neues_spiel(int(sys.argv[1])); MX = {}
while s.datum < datetime.date(2018, 12, 3):
    spiel.woche(s)
    for p in PO.aktive(s):
        if not p["partei"] or p["chef"]: continue
        ch = PO.chef(s, p["partei"]); g = p["groll_partei"].get(p["partei"], 0) + (p["groll_person"].get(ch["name"], 0) if ch else 0)
        if g > MX.get(p["name"], (0,))[0]: MX[p["name"]] = (round(g), PO.AUSTRITT[p["typ"]][0], p["typ"], bool(p["amt"]), str(s.datum))
for k, v in sorted(Q.items(), key=lambda z: -len(z[1])): print(f"{k[0]:13s} {k[1]:18s} Zeile {k[2]:5d}  Fälle {len(v):4d}  Mittel {sum(v) / len(v):5.1f}")
top = sorted(MX.items(), key=lambda z: -z[1][0])
print("Politiker (nicht Chef):", len(MX), "| je mit höchstem Stand ab 20:", sum(1 for _, v in top if v[0] >= 20), "| ab Schwelle:", sum(1 for _, v in top if v[0] >= v[1]), "| ab Schwelle ohne Amt:", sum(1 for _, v in top if v[0] >= v[1] and not v[3]))
print(top[:8])

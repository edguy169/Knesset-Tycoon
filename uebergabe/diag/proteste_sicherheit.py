"""Messskript zum Bericht v23 (8. Dezember 2026). Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/proteste_sicherheit.py LAUF BIS
Zählt die Proteste wegen Kennzahlen je Milieu und Kennzahl bis zum Datum und zeigt den Druck der Sicherheitslage je Milieu je Halbjahr. Nur lesen."""
import sys, datetime, collections; sys.path.insert(0, ".")
from kern import spiel, land as LD
seed = int(sys.argv[1]); bis = datetime.date.fromisoformat(sys.argv[2])
s = spiel.neues_spiel(seed); n = 0; dr = collections.defaultdict(list)
while s.datum < bis:
    spiel.woche(s); n += 1
    if n % 4 == 0:
        for m in LD.MIL: dr[(s.datum.year, m)].append(LD.druck_milieu(s, m)["sicherheit"])
c = collections.Counter()
for d, x in s.chronik:
    if x.startswith("Protest ") and " wegen " in x and "endet" not in x: c[(x.split(" wegen ")[0][8:], x.split(" wegen ")[1].split(" ")[0])] += 1
print("##" + __import__("json").dumps({"lauf": seed, "proteste": {f"{m}|{k}": v for (m, k), v in c.items()}, "druck": {f"{j}|{m}": round(sum(v) / len(v), 2) for (j, m), v in dr.items()}}))

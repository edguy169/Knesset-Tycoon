"""Umfragen aller Listen je Halbjahr im Mittel der Läufe (fehlt eine Liste in einem Lauf, zählt sie 0).
Aufruf nach dem Verlaufstest oder kurz.sh: python3 uebergabe/diag/umfragen_halbjahr.py [Ordner, sonst /tmp/verlauf]"""
import json, glob, sys, statistics as st, collections
R = [json.load(open(f)) for f in glob.glob((sys.argv[1] if len(sys.argv) > 1 else "/tmp/verlauf") + "/*.json")]
print(len(R), "Läufe. Echt 2017 nach dem Schnitt der Umfragen: siehe Bericht")
for h in ("2016 H1", "2016 H2", "2017 H1", "2017 H2", "2018 H1", "2018 H2"):
    d = collections.defaultdict(list)
    for r in R:
        for L, v in (r["umfrage_halbjahr"].get(h) or {}).items(): d[L].append(v)
    if d: print(h, " | ".join(f"{L} {sum(v) / len(R):.1f}" for L, v in sorted(d.items(), key=lambda x: -sum(x[1])) if sum(v) / len(R) >= 0.5))

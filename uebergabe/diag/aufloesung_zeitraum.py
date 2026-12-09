"""Auflösungen je Zeitraum und Ursache aus den JSON eines Verlaufstests (Folgeauftrag zu v24, Punkt A, 9. Dezember 2026).
Aufruf: python3 uebergabe/diag/aufloesung_zeitraum.py ORDNER ..."""
import json, sys, glob, collections
ZR = [("bis Mitte 2018", "2015-03-20", "2018-06-30"), ("Mitte 2018 bis Mitte 2019 (echt Dez. 2018)", "2018-07-01", "2019-06-30"),
      ("Mitte 2019 bis 2021", "2019-07-01", "2021-12-31"), ("2022 (echt Juni)", "2022-01-01", "2022-12-31"), ("2023 bis 2026", "2023-01-01", "2026-12-31")]
for o in sys.argv[1:]:
    print(o)
    L = [json.load(open(f)) for f in glob.glob(o + "/*.json") if "dauer" not in f]
    for name, a, b in ZR:
        c = collections.Counter(); n = 0
        for d in L:
            x = [y for y in d.get("aufloesung", []) if a <= y[:10] <= b]
            n += bool(x); c.update(y[11:].split(" (")[0] for y in x)
        print(f"  {name:45s} Läufe {n:2d}  Gründe {dict(c.most_common(6))}")

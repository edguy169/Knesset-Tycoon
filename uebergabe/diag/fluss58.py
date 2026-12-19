# Wählerfluss je Milieu, 2015 gegen 1. und 3. Wahl ab 2019 (Mittel über Läufe). Aufruf fluss58.py vA [vB]
import json, glob, sys, collections
FAM = [("Likud", "Likud"), ("Partei Gantz", "BW"), ("Yisrael Beiteinu", "YB"), ("Yesh Atid", "YA"), ("Shas", "Haredim"), ("UTJ", "Haredim"),
       ("Kulanu", "Kulanu"), ("Jüdisches Heim", "rechts"), ("Tkuma", "rechts"), ("Otzma", "rechts"), ("Yachad", "rechts"), ("Partei Bennett", "rechts"),
       ("Awoda", "links"), ("Zionistische Union", "links"), ("Meretz", "links"), ("Hatnua", "links")]
def fam(k):
    t = k.split("+")
    for p, f in FAM:
        if p in t: return f
    return "andere"
R = []
for v in sys.argv[1:]: R += [json.load(open(f)) for f in glob.glob(f"/tmp/erg_{v}/*.json")]
MIL = ["Russischsprachige", "Säkulares Zentrum", "Traditionelle", "Ultraorthodoxe", "Säkulare Peripherie"]
for m in MIL:
    acc = {s: collections.Counter() for s in ("2015", "1.", "3.")}; n = collections.Counter()
    for r in R:
        mw = r.get("milieu_wahl", [])
        ab = [x for x in mw if x[0] >= "2019"]
        for s, x in (("2015", mw[0] if mw else None), ("1.", ab[0] if ab else None), ("3.", ab[2] if len(ab) > 2 else None)):
            if not x or m not in x[1]: continue
            n[s] += 1
            for k, w in x[1][m].items(): acc[s][fam(k)] += w
    fs = sorted(set().union(*acc.values()), key=lambda f: -acc["1."][f])
    print(m, " | ".join(f"{f} " + "/".join(f"{acc[s][f] / max(1, n[s]):.1f}" for s in ("2015", "1.", "3.")) for f in fs))
print("Spalten je Familie 2015 / 1. Wahl ab 2019 / 3. Wahl ab 2019, Läufe", len(R))

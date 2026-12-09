"""Folgeauftrag 2 zu v25, Punkt 1 b. Wohin die Wähler des Likud je Milieu nach 2019 gehen (aus milieu_wahl des Verlaufstests).
Der Likud zählt mit jeder Liste, auf der er steht (Anteil der Liste, Liste mit Likud). Je Stichtag Mitte der Läufe, Anteil im Milieu.
Aufruf: python3 uebergabe/diag/likud_wanderung.py ORDNER"""
import json, glob, sys, statistics as st, collections
for o in sys.argv[1:]:
    T = collections.defaultdict(lambda: collections.defaultdict(list))
    for f in glob.glob(o + "/*.json"):
        if "dauer" in f: continue
        d = json.load(open(f)); mw = d.get("milieu_wahl") or []
        for i, (t, x) in enumerate(mw[:6]):
            for m, ls in x.items():
                if m == "Drusen": continue
                lik = sum(v for L, v in ls.items() if "Likud" in L.split("+")); T[(i, m)]["Likud"].append(lik)
                for L, v in ls.items():
                    if "Likud" in L.split("+"): continue
                    for p in L.split("+")[:1]: T[(i, m)][p].append(v)
    print(o)
    for m in ("Säkulare Peripherie", "Traditionelle", "Russischsprachige", "Säkulares Zentrum"):
        print(" ", m)
        for i in range(6):
            k = (i, m)
            if k not in T: continue
            n = len(T[k]["Likud"])
            top = sorted(((p, sum(v) / n) for p, v in T[k].items() if p != "Likud"), key=lambda z: -z[1])[:6]
            print(f"    Wahl {i}: Likud Mitte {st.median(T[k]['Likud']):5.1f} (Läufe {n}) | übrige im Mittel: " + ", ".join(f"{p} {v:.1f}" for p, v in top))

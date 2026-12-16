"""Startwahl in Prozent (erste Wahl in anteile_wahl), Mitte und 10/90 % für Likud und Kulanu. Aufruf startpct.py vNNN [vNNN]"""
import json, glob, sys, statistics as st
R = {"Likud": [], "Kulanu": []}
for v in sys.argv[1:]:
    for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json"):
        a = json.load(open(f)).get("anteile_wahl") or []
        if a and a[0][0] < "2015-04-01":
            for p in R: R[p].append(a[0][1].get(p, 0.0))
def q(x, p): x = sorted(x); return x[min(len(x) - 1, int(p * len(x)))]
print(" ".join(f"{p} {st.median(x):.2f} ({q(x,.1):.2f} bis {q(x,.9):.2f})" for p, x in R.items() if x), "echt Likud 23,76, Kulanu 7,61")

"""Sitze einer Partei (Liste, in der sie steht) je Vergleichswahl, Mitte und 10 %/90 %. Aufruf partei_wahl.py PARTEI vNNN [vNNN]"""
import json, glob, sys, statistics as st
P = sys.argv[1]; J = ["2015", "2019a", "2019b", "2020", "2021", "2022", "2026"]; R = {j: [] for j in J}
for v in sys.argv[2:]:
    for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json"):
        d = json.load(open(f))
        for j in J:
            L = (d.get(j) or {}).get("listen") or {}
            R[j].append(sum(k for l, k in L.items() if P in l.split("+")))
def q(x, p): x = sorted(x); return x[min(len(x) - 1, int(p * len(x)))]
print(P, " ".join(f"{j}:{st.median(R[j]):.0f}({q(R[j],.1)}-{q(R[j],.9)},0 in {sum(1 for x in R[j] if x==0)})" for j in J if R[j]))

"""Folgeauftrag zu v45, Punkt 2 a. Summe der beiden größten Listen je Stichtag, Mitte und 10/90 % über die Läufe, gegen echt.
Aufruf zwei_groesste.py vNNN [vNNN]"""
import json, glob, sys, statistics as st
ECHT = {"2015": 54, "2019a": 70, "2019b": 65, "2020": 69, "2021": 47, "2022": 56}
R = {j: [] for j in ECHT}; K = {j: [] for j in ECHT}
for v in sys.argv[1:]:
    for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json"):
        d = json.load(open(f))
        for j in ECHT:
            x = d.get(j)
            if not isinstance(x, dict) or "listen" not in x: continue
            g = sorted(x["listen"].values(), reverse=True) + [0, 0]
            R[j].append(g[0] + g[1]); K[j].append(g[0])
for j, e in ECHT.items():
    L = sorted(R[j])
    if L: print(f"{j}: echt {e}, Spiel Mitte {st.median(L)}, 10 % {L[len(L)//10]}, 90 % {L[len(L)*9//10]}, größte Liste Mitte {st.median(K[j])}")

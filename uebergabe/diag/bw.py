"""Nachtrag 2 zu v46, Punkt 2 a. Je Wahl (2019a, 2019b, 2020) Läufe mit Gantz und Yesh Atid auf einer Liste, Sitze der Liste Gantz
mit Yesh Atid und ohne (Mitte, 10 %, 90 %), dazu Yesh Atid ohne Gantz. Aufruf bw.py vNNN [vNNN]"""
import json, glob, sys, statistics as st
def q(x, p): x = sorted(x); return x[min(len(x) - 1, int(p * len(x)))] if x else None
def fmt(x): return f"{st.median(x):.0f} ({q(x,.1)} bis {q(x,.9)})" if x else "keine"
for j in ("2019a", "2019b", "2020"):
    mit, ohne, ya, n, kein = [], [], [], 0, 0
    for v in sys.argv[1:]:
        for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json"):
            L = (json.load(open(f)).get(j) or {}).get("listen") or {}; n += 1
            g = [l for l in L if "Partei Gantz" in l.split("+")]
            y = [l for l in L if "Yesh Atid" in l.split("+") and "Partei Gantz" not in l.split("+")]
            if g and "Yesh Atid" in g[0].split("+"): mit.append(L[g[0]])
            elif g: ohne.append(L[g[0]])
            else: kein += 1
            if y: ya.append(L[y[0]])
    print(f"| {j} | {len(mit)} von {n} | {fmt(mit)} | {len(ohne)}, {fmt(ohne)} | {kein} | {fmt(ya)} |")

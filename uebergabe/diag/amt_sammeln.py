"""Folgeauftrag zu v45, Punkt 2 a. Wie viel das Amt den beiden größten Listen bringt und wem es nimmt, je Wahl, aus den Kanälen
(likud_kanal.py, ohne Ausgangswert mit Amt gegen ohne Ausgangswert ohne Amt), Punkte der Stimmen. Aufruf amt_sammeln.py NAME..."""
import json, glob, sys, statistics as st, collections
R = collections.defaultdict(lambda: collections.defaultdict(list))
for nm in sys.argv[1:]:
    for f in glob.glob(f"/tmp/kanal_{nm}/*.txt"):
        t = open(f).read()
        if not t.startswith("##"): continue
        r = json.loads(t[2:])
        for e in [dict(r["start"], datum="2015-03-16")] + r["wahlen"]:
            if "ohne Amt" not in e and "ohne Ausgangswert und ohne Amt" not in e: continue
            mit = e["ohne Ausgangswert"]; ohne = e.get("ohne Amt") or e["ohne Ausgangswert und ohne Amt"]
            d = e["datum"]; per = "2015" if d < "2016" else "2019" if d < "2020" else "2020-2021" if d < "2022" else "2022" if d < "2023" else "2023-2026"
            g = sorted(mit, key=lambda L: -mit[L])
            R[per]["zwei Größte mit Amt"].append(mit[g[0]] + mit[g[1]]); R[per]["zwei Größte ohne Amt"].append(ohne.get(g[0], 0) + ohne.get(g[1], 0))
            R[per]["Gewinn Größte"].append(mit[g[0]] - ohne.get(g[0], 0)); R[per]["Gewinn Zweite"].append(mit[g[1]] - ohne.get(g[1], 0))
            R[per]["Verlust der übrigen"].append(sum(ohne.get(L, 0) - mit[L] for L in g[2:]))
for per in sorted(R):
    print(per, f"({len(R[per]['Gewinn Größte'])} Wahlen)", ", ".join(f"{k} {st.mean(v):.1f}" for k, v in R[per].items()))

"""Gründet Gantz, wann, wie stark ist seine Partei, mit wem tritt sie an. Aus den gesicherten Läufen.
Aufruf: python3 uebergabe/diag/gantz.py /tmp/verlauf_v107"""
import sys, json, glob, statistics as st, collections
R = [json.load(open(f)) for f in sorted(glob.glob(sys.argv[1] + "/*.json"), key=lambda x: int(x.split("/")[-1][:-5]))]
gr = []; jahr = collections.Counter(); weg = collections.Counter()
for r in R:
    g = [x for x in r["spaltungen"] if "Gantz gründet" in x]
    if g: gr.append(g[0][:10]); jahr[g[0][:4]] += 1
print("Läufe", len(R), "Gantz gründet in", len(gr), "nach Jahr", dict(sorted(jahr.items())))
# Stärke, gezähltes Ergebnis der Listen mit Partei Gantz je Wahl nach der Gründung
erste = []; allein = []; mit = collections.Counter(); alle = []
for r in R:
    w = [x for x in r["wahltag"] if "Gantz" in x[1]]
    tage = sorted({x[0] for x in w})
    for i, t in enumerate(tage):
        x = [y for y in w if y[0] == t][0]
        (erste if i == 0 else alle).append(x[3])
    for k in ("2019a", "2019b", "2020", "2021", "2022"):
        for L, n in (r.get(k, {}).get("wahl", r.get(k, {})).get("listen", {}) or {}).items():
            if "Partei Gantz" in L:
                mit[(k, "allein" if L == "Partei Gantz" else "mit " + "+".join(sorted(p for p in L.split("+") if p != "Partei Gantz")))] += 1
                if L == "Partei Gantz": allein.append((k, n))
print("gezähltes Ergebnis der Liste mit Gantz, erste Wahl nach der Gründung, Mitte", round(st.median(erste), 1) if erste else None, "%, größte", max(erste) if erste else None, ", spätere Wahlen Mitte", round(st.median(alle), 1) if alle else None)
for k in ("2019a", "2019b", "2020", "2021", "2022"):
    z = {a: n for (kk, a), n in mit.items() if kk == k}
    print(k, "Sitze nach Umfrage am echten Wahltag, Läufe mit Gantz", sum(z.values()), dict(sorted(z.items(), key=lambda q: -q[1])[:6]))
    v = [n for r in R for L, n in (r.get(k, {}).get("wahl", r.get(k, {})).get("listen", {}) or {}).items() if "Partei Gantz" in L]
    if v: print("     Sitze der Liste mit Gantz, Mitte", st.median(v), "Spanne", min(v), "bis", max(v), ", größte Mittepartei Mitte", st.median([r[k].get("wahl", r[k])["mitte_max"] for r in R if k in r]))
print("Weg der Partei Gantz:", collections.Counter(" ".join(x.split()[1:4]) for r in R for x in r["schicksal"] if "Gantz" in x).most_common(8))

"""Folgeauftrag zu v27. Gantz, Partei Bennett, Arbeitspartei, Yesh Atid, Kulanu und Likud an der ersten Wahl ab 2019 (Stimmen in %),
dazu wie oft Gantz da ist und mit wem er auf einer Liste steht. Aufruf: python3 uebergabe/diag/mitte_2019.py ORDNER ..."""
import json, glob, sys, statistics as st, collections
for o in sys.argv[1:]:
    n = tot = 0; v = collections.defaultdict(list); listen = collections.Counter()
    for f in glob.glob(o + "/*.json"):
        if "dauer" in f: continue
        d = json.load(open(f)); ws = [x for x in d["anteile_wahl"] if x[0] >= "2019"]
        if not ws: continue
        a = ws[0][1]; tot += 1
        for p in ("Partei Gantz", "Partei Bennett", "Awoda", "Yesh Atid", "Kulanu", "Likud"):
            v[p].append(sum(x for k, x in a.items() if p in k.split("+") or (p == "Awoda" and k == "Zionistische Union")))
        g = [k for k in a if "Partei Gantz" in k.split("+")]
        if g: n += 1; listen[g[0]] += 1
    print(o.rstrip("/").split("/")[-1], f"Gantz da {n} von {tot}", dict(listen.most_common(4)))
    print("   Mitte (nur Läufe mit der Partei, Stimmen der ganzen Liste)", {p: round(st.median([x for x in xs if x] or [0]), 1) for p, xs in v.items()})

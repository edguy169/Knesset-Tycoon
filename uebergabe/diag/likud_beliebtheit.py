"""Folgeauftrag 2 zu v25, Punkt 1 c. Beliebtheit des Likud-Chefs je Milieu und Laune je Milieu mit der Regierung je Halbjahr,
Mitte der Läufe, aus den neuen Aufzeichnungen des Verlaufstests. Aufruf: python3 uebergabe/diag/likud_beliebtheit.py ORDNER"""
import json, glob, sys, statistics as st, collections
M = ("Säkulare Peripherie", "Traditionelle", "Nationalreligiöse", "Russischsprachige", "Säkulares Zentrum", "Arabische Bürger")
for o in sys.argv[1:]:
    B = collections.defaultdict(lambda: collections.defaultdict(list)); L = collections.defaultdict(lambda: collections.defaultdict(list)); G = collections.defaultdict(list); N = collections.Counter()
    for f in glob.glob(o + "/*.json"):
        if "dauer" in f: continue
        d = json.load(open(f))
        for t, name, x in d.get("beliebtheit_likud_milieu") or []:
            if not isinstance(x, dict): continue
            j = t[:4]; N[(j, name == "Benjamin Netanyahu")] += 1
            for m in M: B[j][m].append(x[m])
        for t, k, x in d.get("laune_halbjahr") or []:
            if not isinstance(x, dict): continue
            j = t[:4]
            for m in M: L[j][m].append(x[m])
            G[j].append(k.startswith("Likud"))
    print(o)
    print("  Beliebtheit Likud-Chef je Milieu (Mitte der Vierteljahre), Anteil Netanyahu")
    for j in sorted(B): print("   ", j, " ".join(f"{m[:6]} {st.median(B[j][m]):5.1f}" for m in M), f"| Netanyahu {N[(j, True)] / max(1, N[(j, True)] + N[(j, False)]):.2f}")
    print("  Laune je Milieu mit der Regierung (Mitte der Halbjahre), Anteil Likud an der Spitze")
    for j in sorted(L): print("   ", j, " ".join(f"{m[:6]} {st.median(L[j][m]):6.2f}" for m in M), f"| Likud Kopf {sum(G[j]) / max(1, len(G[j])):.2f}")

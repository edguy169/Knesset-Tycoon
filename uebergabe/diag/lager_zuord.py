"""Nachtrag 1 v2 zu v44, Punkt 1c. Lager je Partei aus amt_spur, gleich oder gegen das Lager des Likud, je Zeitraum."""
import json, glob, sys, collections
Z = collections.defaultdict(collections.Counter)
for spur in sys.argv[1:]:
    for f in glob.glob(f"/tmp/amtspur/{spur}_*.txt"):
        for z in open(f):
            if not z.startswith("##"): continue
            r = json.loads(z[2:]); lg = r["lager"]
            ll = next((lg[L] for L in lg if "Likud" in L.split("+")), None)
            per = "2015" if r["datum"] < "2016" else ("2016-2020" if r["datum"] < "2021" else "2021-2022")
            for L, a in lg.items():
                for p in L.split("+"): Z[(p, per)]["mit Likud" if ll and a == ll else ("gegen Likud" if ll else "ohne Likud")] += 1
for (p, per), c in sorted(Z.items()):
    print(f"{p:22s} {per:10s} " + ", ".join(f"{k} {v}" for k, v in c.most_common()))

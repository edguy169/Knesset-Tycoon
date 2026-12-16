"""Problemliste 117. Kanal Amt zerlegt, Likud-Liste in Punkten, ohne Ausgangswert, je Zeitraum gegen die Startwahl. Aufruf amt_zerl.py NAME..."""
import json, glob, sys, statistics as st, collections
R = collections.defaultdict(lambda: collections.defaultdict(list)); C = collections.defaultdict(list)
def lik(d): return sum(x for L, x in d.items() if "Likud" in L.split("+"))
for nm in sys.argv[1:]:
    for f in glob.glob(f"/tmp/kanal_{nm}/*.txt"):
        t = open(f).read()
        if not t.startswith("##"): continue
        r = json.loads(t[2:]); s0 = r["start"]
        if "Amt nur Likud" not in s0: continue
        b0 = lik(s0["ohne Ausgangswert und ohne Amt"])
        st0 = {k: lik(s0[k]) - b0 for k in ("Amt nur Likud", "Amt ohne Likud", "Amt nur anderes Lager", "Amt nur eigenes Lager ohne Likud")}
        st0["alle"] = lik(s0["ohne Ausgangswert"]) - b0
        for e in r["wahlen"]:
            if "Amt nur Likud" not in e: continue
            d = e["datum"]; per = "2019" if d < "2020" else "2020-2021" if d < "2022" else "2022" if d < "2023" else "2023-2026"
            b = lik(e["ohne Amt"])
            x = {k: lik(e[k]) - b for k in ("Amt nur Likud", "Amt ohne Likud", "Amt nur anderes Lager", "Amt nur eigenes Lager ohne Likud")}
            x["alle"] = lik(e["ohne Ausgangswert"]) - b
            for k in x: R[per][k].append(x[k] - st0[k])
            if "Amt nur Likud, Chance der Startwahl" in e:
                R[per]["davon Kreis der Wähler"].append(lik(e["Amt nur Likud, Chance der Startwahl"]) - b - st0["Amt nur Likud"])
                R[per]["davon Chance und Knappheit"].append(lik(e["Amt nur Likud"]) - lik(e["Amt nur Likud, Chance der Startwahl"]))
            C[per].append(e.get("amt_likud", {}).get("c", 0))
print("Änderung gegen die Startwahl, Punkte der Likud-Liste (negativ kostet den Likud), Mittel")
for per in sorted(R):
    print(f"{per} ({len(C[per])} Wahlen, Chance Likud Mitte {st.median(C[per]):.2f}): " + ", ".join(f"{k} {st.mean(v):+.1f}" for k, v in R[per].items()))

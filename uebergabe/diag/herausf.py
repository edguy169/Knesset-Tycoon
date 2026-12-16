"""FBU. Herausforderungen im Likud je Messung. Aufruf herausf.py vNNN [vNNN]"""
import json, glob, sys, collections
Z = collections.Counter(); L = []
for v in sys.argv[1:]:
    for f in sorted(glob.glob(f"/tmp/erg_{v}/[0-9]*.json")):
        d = json.load(open(f)); i = f.split("/")[-1][:-5]
        for x in d.get("herausforderungen", []):
            if x[1] != "Likud": continue
            Z["alle"] += 1; Z["gegen " + ("Netanyahu" if x[4] == "Benjamin Netanyahu" else "anderen")] += 1
            if x[8]: Z["gewonnen gegen " + ("Netanyahu" if x[4] == "Benjamin Netanyahu" else "anderen")] += 1
            if x[4] == "Benjamin Netanyahu" or x[2] == "Benjamin Netanyahu": L.append((v, i) + tuple(x))
        for c in d.get("chefwechsel", []):
            if "Chef von Likud" in c: Z["Chefwechsel Likud"] += 1
        for u in d.get("urteile", []):
            if "Netanyahu" in u and "gesperrt" in u: Z["Netanyahu gesperrt"] += 1
print(dict(Z))
for x in L: print(x)

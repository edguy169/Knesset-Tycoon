"""Eichrunde 1.2, wohin die Wähler einer Partei gehen und wann es kippt. python wanderung.py <Partei> <Ordner>
Je Jahr der Schnitt über alle Läufe (Anteil im Milieu, Bindung, Zufriedenheit), dann der Vergleich nach Chef und nach Abspaltungen."""
import json, sys, glob, os, collections, statistics as st
p, od = sys.argv[1:3]; E = [json.load(open(f)) for f in sorted(glob.glob(od + "/*.json"), key=lambda f: int(os.path.basename(f)[:-5]))]
E = [e for e in E if not e["fehler"]]; M = list(E[0]["jahre"][0]["milieus"]); JU = [m for m in M if m not in ("Arabische Bürger", "Drusen", "Ultraorthodoxe")]
f = lambda v: f"{st.mean(v):.1f}" if v else "-"
J = sorted({z["jahr"] for e in E for z in e["jahre"]}); Z = {(e["saat"], z["jahr"]): z for e in E for z in e["jahre"]}
print(len(E), "Läufe\n\n| Anfang | " + " | ".join(m[:12] for m in JU) + " | Bindung | Zufriedenheit | Verdruss |\n|" + "---|" * (len(JU) + 4))
for j in J:
    X = [Z[k] for k in Z if k[1] == j]
    print(f"| {j} | " + " | ".join(f([x["milieus"][m].get(p, 0.0) for x in X]) for m in JU) + f" | {f([st.mean(x['bindung'][p][m] for m in JU) for x in X if p in x['bindung']])} | {f([10 * st.mean(x['laune'][p][m] for m in JU) for x in X if p in x['laune']])} (mal 10) | {f([st.mean(x['verdruss'].get(m, 0) for m in JU) for x in X])} |")
def fam(q, x): return q if not q.startswith("Partei") else "neue Parteien"
for a, b in ((2017, 2021), (2021, 2024), (2024, 2028)):
    D = collections.defaultdict(list)
    for e in E:
        x, y = Z.get((e["saat"], a)), Z.get((e["saat"], b))
        if not x or not y: continue
        c = collections.Counter()
        for m in JU:
            for q, v in y["milieus"][m].items(): c[fam(q, y)] += v / len(JU)
            for q, v in x["milieus"][m].items(): c[fam(q, x)] -= v / len(JU)
        for q in c: D[q].append(c[q])
    r = sorted(((sum(v) / len(E), q) for q, v in D.items()), reverse=True); print(f"\n{a} bis {b}: " + ", ".join(f"{q} {v:+.1f}" for v, q in r if abs(v) >= 0.4))
print("\n| Wechsel | Fälle | Anteil Jahr davor | im Jahr | Jahr danach |\n|---|---|---|---|---|")
sh = lambda z: st.mean(z["milieus"][m].get(p, 0.0) for m in JU)
W = collections.defaultdict(list)
for e in E:
    for j in J[1:-1]:
        a, b, c = (Z.get((e["saat"], x)) for x in (j - 1, j, j + 1))
        if not (a and b and c): continue
        ch = lambda z: (z["chefs"].get(p) or [None])[0]
        gr = [x for d, x in e["ereignisse"] if d[:4] == str(j - 1) and "spaltet sich ab" in x and p in x]
        reg = lambda z: "führt" if (z["koalition"] or [None])[0] == p else ("Partner" if p in z["koalition"] else "Opposition")
        if ch(a) != ch(b): W["neuer Chef"].append((sh(a), sh(b), sh(c)))
        if gr: W["Abspaltung"].append((sh(a), sh(b), sh(c)))
        if reg(b) != "führt" and reg(a) == "führt": W["Regierung verloren"].append((sh(a), sh(b), sh(c)))
        if ch(a) == ch(b) and not gr and reg(a) == reg(b) == "führt": W["nichts davon, regiert"].append((sh(a), sh(b), sh(c)))
for k, v in W.items(): print(f"| {k} | {len(v)} | " + " | ".join(f([x[i] for x in v]) for i in range(3)) + " |")
E2 = [(e["saat"], (Z.get((e["saat"], J[-1])) or {}).get("chefs", {}).get(p, [None])[0], round(sh(Z[(e["saat"], J[-1])]), 1)) for e in E if (e["saat"], J[-1]) in Z]
g = collections.defaultdict(list)
for _, c, v in E2: g[c].append(v)
print("\nChef Ende:", {c: (len(v), round(st.mean(v), 1)) for c, v in g.items()})

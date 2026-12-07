"""Punkt B aus den Läufen des Verlaufstests. Regierung ohne Likud bis Ende 2022, Anklage gegen Netanyahu, Wahlen und Patt ab 2019,
arabische Listen getrennt, Rotation. Aufruf nach dem Verlaufstest: python3 uebergabe/diag/ohne_likud_laeufe.py [Ordner]"""
import json, glob, sys, collections, re
R = [json.load(open(f)) for f in sorted(glob.glob((sys.argv[1] if len(sys.argv) > 1 else "/tmp/verlauf") + "/*.json"))]
def teile(x): return x.split(" (")[0].replace("Regierung ", "").split(" ", 1)[-1].split("+") if x[:4].isdigit() else x.split(" (")[0].replace("Regierung ", "").split("+")
def ohne_likud(x): return "keine" not in x and not any("Likud" in t for t in teile(x))
ol = [[x for x in r["regierungen"] if x[:10] < "2023-01-01" and ohne_likud(x)] for r in R]
print(f"{len(R)} Läufe. Regierung ohne Likud bis Ende 2022 in {sum(1 for x in ol if x)} Läufen")
for x in ol:
    for y in x[:1]: print("   ", y[:120])
ank = [next((x[:10] for x in r["anklagen"] if "Netanyahu" in x), None) for r in R]
print("Anklage gegen Netanyahu in", sum(1 for a in ank if a), "Läufen, Jahr", dict(collections.Counter(a[:4] for a in ank if a)), "(echt November 2019)")
ARAB = ("Hadash", "Ra'am", "Balad", "Ta'al", "Vereinte Liste")
def sitze(w):
    d = {}
    for t in w.split(" ", 2)[2].split(", "):
        m = re.match(r"(.+) (\d+)$", t.strip())
        if m: d[m.group(1)] = int(m.group(2))
    return d
n_w = 0; getrennt = 0; raam_allein = 0; patt = 0; lik = []
for r in R:
    for w in r["wahl_ergebnisse"]:
        if not ("2019-01-01" <= w[:10] < "2023-01-01"): continue
        d = sitze(w); n_w += 1
        ar = [k for k in d if any(a in k for a in ARAB)]
        if len(ar) >= 2: getrennt += 1
        if any(k == "Ra'am" for k in ar): raam_allein += 1
        lik.append(d.get("Likud", 0))
print(f"Wahlen 2019 bis 2022 in allen Läufen {n_w}, davon mit mindestens zwei arabischen Listen im Parlament {getrennt}, mit Ra'am als eigener Liste {raam_allein}")
kn = [sum(1 for x in r["regierungen"] if "2019-01-01" <= x[:10] < "2023-01-01" and "keine" in x) for r in R]
print("Regierungsbildungen ohne Ergebnis 2019 bis 2022 je Lauf (Patt):", dict(collections.Counter(kn)))
print("Likud bei diesen Wahlen (unten, Mitte, oben):", sorted(lik)[len(lik) // 10], sorted(lik)[len(lik) // 2], sorted(lik)[9 * len(lik) // 10])

"""Sammelt die Zeilen ## aus uebergabe/diag/likud_milieu_echt.py (Dateien als Argumente) und zeigt das Mittel der Läufe gegen echt,
je Ort und Parteifamilie, dazu je Milieu im ganzen Land. Aufruf: python3 uebergabe/diag/likud_milieu_echt_sammeln.py DATEI..."""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
R = []
for f in sys.argv[1:]:
    for z in open(f, encoding="utf-8"):
        if z.startswith("##"): R.append(json.loads(z[2:]))
FAM = ("Likud", "Kulanu", "nationalreligiös", "Shas", "UTJ", "Yisrael Beiteinu", "Mitte-links", "arabisch", "aus dem Likud")
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "likud_milieu_echt.py"), encoding="utf-8").read()
ECHT = eval(src[src.index("ECHT = ") + 7:src.index("seed = int")])
def m(k, o, f): return sum(r[k][o][f] for r in R) / len(R)
print(len(R), "Läufe, Wahltage", sorted(r["d19"] for r in R))
print("| Ort | Familie | Spiel 2015 | Spiel 2019 | Änderung | echt 2015 | echt 2019 | Änderung | Spiel 2019 minus echt |"); print("|---|---|---|---|---|---|---|---|---|")
for o in ECHT:
    for f in FAM[:-1]:
        a, b = m("b15", o, f), m("b19", o, f); e15, e19 = ECHT[o][0][f], ECHT[o][1][f]
        if max(a, b, e15, e19) < 2: continue
        print("| %s | %s | %.1f | %.1f | %+.1f | %.1f | %.1f | %+.1f | %+.1f |" % (o, f, a, b, b - a, e15, e19, e19 - e15, b - e19))
print(); print("Je Milieu im Land, Spiel 2015 -> 2019 (Mittel)")
for mi in R[0]["m15"]:
    print("  %-20s" % mi, " ".join("%s %.0f->%.0f" % (f[:8], m("m15", mi, f), m("m19", mi, f)) for f in FAM if max(m("m15", mi, f), m("m19", mi, f)) >= 2))

"""Folgeauftrag zu v22, BN. Gegenproben der Ressorts am Ergebnis, aus den Läufen des Verlaufstests. Startregierung 2015 (Finanzen,
Bildung, Verteidigung), Eintritt von Yisrael Beiteinu über eine Erweiterung (echt 2016 Verteidigung), Regierungen ohne Likud und ohne
Ultraorthodoxe mit Yisrael Beiteinu (echt 2021 Finanzen bei Yisrael Beiteinu, Religion bei Yamina).
Aufruf nach dem Verlaufstest oder kurz.sh: python3 uebergabe/diag/ressort_laeufe.py [Ordner]"""
import json, glob, sys, collections
R = [json.load(open(f)) for f in glob.glob((sys.argv[1] if len(sys.argv) > 1 else "/tmp/verlauf") + "/*.json")]
C = collections.Counter
st = C(); stb = C(); stv = C(); erw = C(); o_fin = C(); o_rel = C(); n_st = n_erw = n_o = 0
for r in R:
    L = r.get("ressort_log") or []
    if L and L[0][1] == "Bildung" and set(L[0][2]) == {"Likud", "Kulanu", "JH", "Shas", "UTJ"}:
        h = L[0][4]; n_st += 1; st[h.get("Finanzen")] += 1; stb[h.get("Bildung")] += 1; stv[h.get("Verteidigung")] += 1
    for d, art, c, neu, h in L:
        if art == "Erweiterung" and "YB" in neu and d[:4] <= "2018" and c[0] == "Likud":
            n_erw += 1; erw[", ".join(sorted(x for x, y in h.items() if y == "YB"))] += 1
        if art == "Bildung" and "YB" in c and "Likud" not in c and "Shas" not in c and "UTJ" not in c:
            n_o += 1; o_fin[h.get("Finanzen")] += 1; o_rel[h.get("Religionsangelegenheiten")] += 1
print(len(R), "Läufe")
print("Startregierung 2015, echte Koalition in", n_st, "| Finanzen", dict(st), "| Bildung", dict(stb), "| Verteidigung", dict(stv))
print("Eintritt von Yisrael Beiteinu über eine Erweiterung bis 2018 in", n_erw, "| Ressorts", dict(erw))
print("Regierungen ohne Likud und Ultraorthodoxe mit Yisrael Beiteinu", n_o, "| Finanzen", dict(o_fin), "| Religion", dict(o_rel))

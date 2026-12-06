"""Stürze von Netanyahu im Verlaufstest, je Fall wer, wann, Lage des Likud (letzte zwei Wahlergebnisse in %, Regierung oder Opposition).
Aufruf: python3 uebergabe/diag/netanyahu_sturz.py /tmp/verlauf_v113"""
import sys, json, glob, collections
POL = {p["name"]: p for p in json.load(open("daten/politiker_2015.json", encoding="utf-8"))} if True else {}
R = [json.load(open(f)) for f in sorted(glob.glob(sys.argv[1] + "/*.json"))]
faelle = []
for i, r in enumerate(R):
    for x in r["stuerze"]:
        if "stürzt Benjamin Netanyahu" not in x: continue
        d = x[:10]; wer = x[11:].split(" stürzt")[0]
        lik = [(t, v) for t, L, _, v, *_ in r["wahltag"] if "Likud" in L.split("+") and t <= d]
        reg = [y for y in r["regierungen"] if y[:10] <= d]
        letzte = reg[-1][11:].split(" (")[0] if reg else ""
        kopf = letzte.replace("Regierung ", "").split("+")[0]
        faelle.append(dict(lauf=i, datum=d, wer=wer, typ=(POL.get(wer) or {}).get("typ"), likud=[round(v, 1) for t, v in lik[-2:]], kopf=kopf,
                           tage_nach_wahl=min([(__import__("datetime").date.fromisoformat(d) - __import__("datetime").date.fromisoformat(t)).days for t in r["wahlen"] if t <= d] or [None])))
print("Läufe", len(R), "mit Sturz", len({f["lauf"] for f in faelle}), "Fälle", len(faelle))
print("Herausforderer:", collections.Counter((f["wer"], f["typ"]) for f in faelle).most_common(8))
print("Jahr:", sorted(collections.Counter(f["datum"][:4] for f in faelle).items()))
print("Likud führt die Regierung beim Sturz:", sum(1 for f in faelle if f["kopf"] == "Likud"), "| nicht:", sum(1 for f in faelle if f["kopf"] != "Likud"))
print("Likud bei der letzten Wahl schwächer als davor:", sum(1 for f in faelle if len(f["likud"]) == 2 and f["likud"][1] < f["likud"][0]), "| stärker oder gleich:", sum(1 for f in faelle if len(f["likud"]) == 2 and f["likud"][1] >= f["likud"][0]), "| nur eine Wahl:", sum(1 for f in faelle if len(f["likud"]) < 2))
for f in faelle: print("  ", f)

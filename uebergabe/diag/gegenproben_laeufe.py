"""Gegenproben aus den Läufen des Verlaufstests. Lieberman (Eintritt über Erweiterung bis Ende 2017, Austritt 2017 bis April 2019,
erste Regierung ab 2019), Ya'alon, Kulanu und Yesh Atid in den Umfragen, Herzog.
Aufruf nach dem Verlaufstest: python3 uebergabe/diag/gegenproben_laeufe.py [Ordner]"""
import json, glob, sys
R = [json.load(open(f)) for f in sorted(glob.glob((sys.argv[1] if len(sys.argv) > 1 else "/tmp/verlauf") + "/*.json"))]
def yb(x): return "Yisrael Beiteinu" in x or "YB" in x.split(" (")[0].replace(",", "+").replace(" ", "+").split("+")
def med(v): v = sorted(v); return v[len(v) // 2] if v else None
ein = sum(1 for r in R if any(x[:10] < "2018-01-01" and yb(x) for x in r["erweiterung"]))
aus = sum(1 for r in R if any("2017-01-01" <= x[:10] < "2019-04-09" and "verlässt die Koalition" in x and yb(x.split(" verlässt")[0]) for x in r["partner_weg"]))
erste = [next((x for x in r["regierungen"] if x[:10] >= "2019-01-01" and "keine" not in x), "") for r in R]
print(f"{len(R)} Läufe. Yisrael Beiteinu: Eintritt über Erweiterung bis Ende 2017 in {ein}, Austritt 2017 bis April 2019 in {aus}, erste Regierung ab 2019 mit {sum(1 for x in erste if x and yb(x))}, ohne {sum(1 for x in erste if x and not yb(x))}, keine {sum(1 for x in erste if not x)}")
print("Ya'alon verlässt den Likud bis April 2019 in", sum(1 for r in R if any(x[:10] < "2019-04-09" and "Likud" in x for x in r["yaalon"])), "Läufen")
print("Herzog gestürzt bis April 2019 in", sum(1 for r in R if any(x[:10] < "2019-04-09" and "Isaac Herzog" in x.split(" stürzt ")[1] for x in r["stuerze"] if " stürzt " in x)), "Läufen")
for L, echt in (("Kulanu", "10, dann 6 bis 7"), ("Yesh Atid", "19 bis 26"), ("Shas", "Ergebnis 2019 8"), ("Vereinte Liste", "11 bis 13"), ("Likud", "nicht nachgeschlagen"), ("Zionistische Union", "nicht nachgeschlagen"), ("Yisrael Beiteinu", "nicht nachgeschlagen"), ("Jüdisches Heim", "nicht nachgeschlagen")):
    print(f"Umfragen {L:20s}", " ".join(f"{h} {med([r['umfrage_halbjahr'].get(h, {}).get(L) for r in R if r['umfrage_halbjahr'].get(h, {}).get(L) is not None])}" for h in ("2016 H1", "2016 H2", "2017 H1", "2017 H2", "2018 H1", "2018 H2")), "| echt", echt)

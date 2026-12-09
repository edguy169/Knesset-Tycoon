"""Abgleich der Positionen in daten/daten_2015.json mit den Tabellen „Positionen auf der Achse …“ im Doc (Folgeauftrag 3 zu v24, Punkt 2,
9. Dezember 2026). Aufruf aus dem Hauptordner: python3 uebergabe/diag/positionen_abgleich.py"""
import json, re, glob
K = sorted(glob.glob("uebergabe/Konzept v*.md"))[-1]
T = open(K, encoding="utf-8").read().split("\n")
ACHSE = {"Sicherheit": "S", "Nation": "N", "Religion und Staat": "R", "Wirtschaft": "W", "Freiheit und Ordnung": "F"}
doc = {}; a = None
for i, z in enumerate(T):
    m = re.match(r"### Positionen auf der Achse (.+?) \(", z)
    if m: a = ACHSE.get(m.group(1)); continue
    if a and z.startswith("### "): a = None
    if a and z.startswith("| ") and not z.startswith("| Partei") and not z.startswith("| ---"):
        c = [x.strip() for x in z.strip("|").split("|")]
        w = c[1].replace("−", "-").replace("+", "") if len(c) > 1 else ""
        if re.fullmatch(r"-?\d+(\.\d+)?", w): doc.setdefault(c[0], {})[a] = (float(w), i + 1)
D = json.load(open("daten/daten_2015.json", encoding="utf-8"))["positionen"]
# Änderungen aus daten/final_v2.json (Abschnitt A) gelten im Wählermodell über den Daten (kern/waehler.py, aendern)
for k_, v_ in json.load(open("daten/final_v2.json", encoding="utf-8"))["A"].items():
    t_ = k_.split("/")
    if t_[0] == "positionen" and len(t_) == 3: D.setdefault(t_[1], {})[t_[2]] = float(v_)
print("Doc", K)
n = 0
for p in sorted(set(doc) | set(D)):
    for x in "SNRWF":
        d = doc.get(p, {}).get(x); c = D.get(p, {}).get(x)
        if d is None and c is None: continue
        if d is None or c is None or abs(d[0] - c) > 1e-9:
            n += 1; print(f"{p:20s} {x}  Doc {d[0] if d else '-':>6}  (Zeile {d[1] if d else '-'})  daten_2015 {c if c is not None else '-':>6}")
print("Abweichungen", n)
# Dasselbe für die Positionen der Verhandlung (daten/daten.json, POS), die auch für Parteien gelten, die erst im Spiel ins Wählermodell
# kommen (Zehut, kern/spiel.py _zehut)
V = json.load(open("daten/daten.json", encoding="utf-8"))["POS"]; n = 0
for p in sorted(set(doc) | set(V)):
    for x in "SNRWF":
        d = doc.get(p, {}).get(x); c = V.get(p, {}).get(x)
        if d is None and c is None: continue
        if d is None or c is None or abs(d[0] - c) > 1e-9:
            n += 1; print(f"daten.json {p:20s} {x}  Doc {d[0] if d else '-':>6}  daten.json {c if c is not None else '-':>6}")
print("Abweichungen daten.json", n)

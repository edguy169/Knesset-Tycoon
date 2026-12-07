"""Punkt A und D aus den Läufen des Verlaufstests. Überfall der Hamas je Lauf (kommt er, wann, woran scheitert jeder Versuch), Verlauf
von Bedrohung und Aufklärung, Budget der Nachrichtendienste, Ereignisse in den 12 Monaten vor jedem Versuch. Dazu Otzma 2026 gegen
Überfall, Bekanntheit Ben-Gvirs und Anteil der Kahanisten.
Aufruf nach dem Verlaufstest: python3 uebergabe/diag/okt7_laeufe.py [Ordner]"""
import json, glob, sys, collections
R = [json.load(open(f)) for f in sorted(glob.glob((sys.argv[1] if len(sys.argv) > 1 else "/tmp/verlauf") + "/*.json"))]
def med(v): v = sorted(x for x in v if x is not None); return v[len(v) // 2] if v else None
def band(v): v = sorted(x for x in v if x is not None); return f"{v[int(.1 * len(v))]}, {v[len(v) // 2]}, {v[min(len(v) - 1, int(.9 * len(v)))]}" if v else "keine"
kam = [r for r in R if any(v.get("kam") for v in r["okt7"])]
print(f"{len(R)} Läufe. Überfall bis Ende 2025 in {len(kam)} Läufen, Daten", sorted(v["datum"] for r in kam for v in r["okt7"] if v.get("kam")))
V = [v for r in R for v in r["okt7"] if "fehler" not in v]
gr = collections.Counter()
for v in V:
    if v["kam"]: gr["kam"] += 1
    else: gr["aufgedeckt und vereitelt" if v.get("aufgedeckt") else "Bedrohung unter 55"] += 1
print("Versuche", len(V), dict(gr))
print("beim ersten Versuch (Oktober 2023): Bedrohung", band([r["okt7"][0]["bedrohung"] for r in R if r["okt7"]]), "| Aufklärung", band([r["okt7"][0]["aufklaerung"] for r in R if r["okt7"]]),
      "| Budget der Nachrichtendienste in Schritten von 10 % seit dem Start", dict(sorted(collections.Counter(r["okt7"][0]["budget"] for r in R if r["okt7"]).items())),
      "| Chance der Überraschung", band([r["okt7"][0].get("chance") for r in R if r["okt7"]]))
for k, n in (("wellen", "Anschlagswellen"), ("runden", "Raketenrunden"), ("gross", "große Anschläge"), ("vereitelt", "vereitelte große Anschläge"), ("einsatz", "Meldungen zu Einsätzen gegen die Hamas (Beginn und Ende)")):
    print(f"   in den 12 Monaten vor dem ersten Versuch, {n}: Mittel {sum(r['okt7'][0][k] for r in R if r['okt7']) / max(1, len(R)):.1f}, Läufe mit mindestens einem {sum(1 for r in R if r['okt7'] and r['okt7'][0][k])}")
print("Verlauf je Jahr (Mitte der Läufe, jeweils erstes Vierteljahr): Jahr, Bedrohung Hamas, Basis, Aufklärung, Läufe mit Budget über plus 20 %")
for j in range(2019, 2027):
    z = [next((x for x in r["okt7_reihe"] if x[0][:4] == str(j)), None) for r in R]; z = [x for x in z if x]
    print(f"   {j}  {med([x[1] for x in z])}  {med([x[2] for x in z])}  {med([x[3] for x in z])}  {sum(1 for x in z if (x[4] or 0) > 2)} von {len(z)} | Bedrohung ab 55 in {sum(1 for x in z if x[1] >= 55)}, Aufklärung unter 75 in {sum(1 for x in z if x[3] < 75)}, beides in {sum(1 for x in z if x[1] >= 55 and x[3] < 75)}")
# Punkt D
def otzma(r): return ((r.get("2026") or {}).get("wahl") or (r.get("2026") or {})).get("listen", {})
def hat(r): return any("Otzma" in k and n for k, n in otzma(r).items())
mit = [r for r in R if hat(r)]; ohne = [r for r in R if not hat(r)]
print(f"Otzma 2026 mit Sitz {len(mit)}, ohne {len(ohne)}")
for nm, G in (("mit Sitz", mit), ("ohne Sitz", ohne)):
    if not G: continue
    le = [r["okt7_reihe"][-1] for r in G if r["okt7_reihe"]]
    print(f"   {nm}: Überfall in {sum(1 for r in G if r in kam)} von {len(G)}, Bekanntheit Ben-Gvir Ende 2026 {band([x[5] for x in le])}, Partei", dict(collections.Counter(str(x[6]) for x in le)),
          "Anteil Kahanisten", band([x[7] for x in le]), "| Regierung ohne Likud bis Ende 2022 in", sum(1 for r in G if any(x[:10] < "2023-01-01" and "keine" not in x and "Likud" not in x.split(" (")[0] for x in r["regierungen"])))
print("Bekanntheit Ben-Gvir je Jahr (Mitte):", [(j, med([next((x[5] for x in r["okt7_reihe"] if x[0][:4] == str(j)), None) for r in R])) for j in range(2019, 2027)])
print("Anteil der Kahanisten je Jahr (Mitte):", [(j, med([next((x[7] for x in r["okt7_reihe"] if x[0][:4] == str(j)), None) for r in R])) for j in range(2019, 2027)])
# Folgeauftrag zu v20, Punkt D und B 3. Otzma auf gemeinsamer Liste, Sitze, Ben-Gvir als Chef, Chef von Ra'am
if R and R[0]["okt7_reihe"] and len(R[0]["okt7_reihe"][0]) >= 12:
    print("Punkt D. Je Jahr (erstes Vierteljahr): Läufe mit Otzma auf gemeinsamer Liste, Läufe mit Sitzen für Otzma, Ben-Gvir Chef, Bekanntheit Ben-Gvir (Mitte) mit und ohne Sitz")
    for j in range(2019, 2027):
        z = [next((x for x in r["okt7_reihe"] if x[0][:4] == str(j)), None) for r in R]; z = [x for x in z if x]
        ms = [x[5] for x in z if x[8]]; os_ = [x[5] for x in z if not x[8]]
        print(f"   {j}  gemeinsame Liste {sum(1 for x in z if x[11] and '+' in x[11])}, Sitze {sum(1 for x in z if x[8])}, Chef {sum(1 for x in z if x[9])}, Bekanntheit mit Sitz {med(ms)} (n {len(ms)}), ohne {med(os_)} (n {len(os_)})")
    print("Punkt B 3. Chef von Ra'am je Jahr:", [(j, dict(collections.Counter(str(next((x[10] for x in r["okt7_reihe"] if x[0][:4] == str(j)), None)) for r in R))) for j in (2019, 2021, 2023, 2026)])
    print("Ermittlung gegen Netanyahu, Jahr des Beginns:", dict(sorted(collections.Counter(x[:4] for r in R for x in r.get("ermittlungen", [])).items())), "| Läufe ohne Ermittlung", sum(1 for r in R if not r.get("ermittlungen")))
    print("tritt allein an (BB):", sorted(x[:10] + x[10:45] for r in R for x in r.get("allein", [])))

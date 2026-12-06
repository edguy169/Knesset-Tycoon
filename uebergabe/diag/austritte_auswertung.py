"""Auswertung zu austritte.py. Aufruf: python3 uebergabe/diag/austritte_auswertung.py [/tmp/austritte]"""
import sys, json, glob, collections, statistics as st
R = [json.load(open(f)) for f in sorted(glob.glob((sys.argv[1] if len(sys.argv) > 1 else "/tmp/austritte") + "/*.json"))]
n = len(R); print("Läufe", n)
def zr(d): return "2015-18" if d < "2019" else ("2019-22" if d < "2023" else "2023-26")
ZR = ("2015-18", "2019-22", "2023-26")
print("\nWahlen je Lauf:", {z: round(sum(1 for r in R for w in r["wahlen"] if zr(w) == z) / n, 2) for z in ZR})
arten = collections.Counter((zr(e["datum"]), e["art"]) for r in R for e in r["ereignisse"])
for a in ("Zufriedenheit auf Stufe 4", "Neuwahl erzwingen", "Rauswurf", "Auflösungsgesetz"):
    print(f"{a:28s} je Lauf:", {z: round(arten[(z, a)] / n, 2) for z in ZR})
E = [e for r in R for e in r["ereignisse"] if e["art"] == "Zufriedenheit auf Stufe 4"]
print(f"\nAustritte wegen Zufriedenheit auf Stufe 4: {len(E)}. Startwert Mitte {st.median([e['start'] for e in E if e['start'] is not None])}, in der Woche davor Mitte {st.median([e['vorher'] for e in E if e['vorher'] is not None])}")
tot = collections.Counter(); hj = collections.Counter(); bet = collections.Counter(); haupt = collections.Counter()
for e in E:
    for k, v in e["summe"].items(): tot[k] += v; bet[k] += 1 if v < 0 else 0
    for k, v in e["halbjahr"].items(): hj[k] += v
    neg = {k: v for k, v in e["summe"].items() if v < 0}
    if neg: haupt[min(neg, key=neg.get)] += 1
print("Quelle | Punkte je Austritt seit Regierungsbeginn | davon im letzten halben Jahr | Austritte mit dieser Quelle | größter Abzug bei")
for k, v in sorted(tot.items(), key=lambda x: x[1]):
    print(f"  {k:55s} {v / len(E):7.1f} {hj[k] / len(E):7.1f} {bet[k]:4d} {haupt[k]:4d}")
print("nach Zeitraum, größter Abzug:")
for z in ZR:
    c = collections.Counter()
    for e in E:
        if zr(e["datum"]) != z: continue
        neg = {k: v for k, v in e["summe"].items() if v < 0}
        if neg: c[min(neg, key=neg.get)] += 1
    print("  ", z, dict(c.most_common(6)))
print("Partei:", collections.Counter(e["partei"] for e in E).most_common(8)); print("Typ des Chefs:", collections.Counter(e["typ"] for e in E).most_common())
print("Wahlen in den 3 Jahren vor dem Austritt:", sorted(collections.Counter(e["wahlen_3j"] for e in E).items()))
print("Mehrheit der Koalition vor dem Austritt, Mitte", st.median([e["mehrheit"] for e in E]), ", unter 61 in", sum(1 for e in E if e["mehrheit"] < 61))
A = [e for r in R for e in r["ereignisse"] if e["art"] == "Auflösungsgesetz"]
print(f"\nAuflösungsgesetz {len(A)}: bringt ein", collections.Counter(("Kopf" if e["partei"] == e["kopf"] else "anderer") for e in A).most_common(), ", Koalition unter 61 Sitzen in", sum(1 for e in A if e["mehrheit"] < 61), ", Anreiz des Einbringers Mitte", st.median([e["anreiz"] for e in A]) if A else None)
print("   je Zeitraum, Koalition vorher unter 61:", {z: f"{sum(1 for e in A if zr(e['datum']) == z and e['mehrheit'] < 61)} von {sum(1 for e in A if zr(e['datum']) == z)}" for z in ZR})
print("\nJe Jahr, Mittel über die Läufe (Quartalswerte)")
print("Jahr | Verdruss Mittel der Milieus | höchster | Empörung Mittel | Zufriedenheit der Partner | kleinste | Quartale ohne Mehrheit | Gruppengroll höchster | Gruppen ab 50")
for j in range(2015, 2027):
    q = [x for r in R for x in r["quartal"] if x["datum"][:4] == str(j)]
    if not q: continue
    vm = st.mean(st.mean(x["verdruss"].values()) for x in q); vx = st.mean(max(x["verdruss"].values()) for x in q); em = st.mean(st.mean(x["empoerung"].values()) for x in q)
    zf = [x["zufrieden"] for x in q if x["zufrieden"] is not None]; zm = [x["zufrieden_min"] for x in q if x["zufrieden_min"] is not None]
    print(f"{j} | {vm:5.1f} | {vx:5.1f} | {em:5.1f} | {st.mean(zf) if zf else 0:5.1f} | {st.mean(zm) if zm else 0:5.1f} | {sum(1 for x in q if x['mehrheit'] < 61)} von {len(q)} | {st.mean(x['groll_max'] for x in q):5.1f} | {st.mean(x['groll_ab50'] for x in q):4.1f}")
print("\nVerdruss je Milieu, Mittel der Läufe, Anfang 2016, 2019, 2022, 2025:")
for m in R[0]["quartal"][0]["verdruss"]:
    print(f"   {m:22s}", " ".join(f"{st.mean([x['verdruss'][m] for r in R for x in r['quartal'] if x['datum'][:4] == str(j)] or [0]):5.1f}" for j in (2016, 2019, 2022, 2025)))
# Kreislauf: Läufe mit vielen Wahlen bis 2022 gegen Austritte und Verdruss danach
print("\nKreislauf, je Lauf: Wahlen bis Ende 2022 | Verdruss Mittel 2023 | Austritte 2023-26 | Wahlen 2023-26")
for r in sorted(R, key=lambda r: sum(1 for w in r["wahlen"] if w < "2023")):
    v23 = [st.mean(x["verdruss"].values()) for x in r["quartal"] if x["datum"][:4] == "2023"]
    print("  ", sum(1 for w in r["wahlen"] if w < "2023"), "|", round(st.mean(v23), 1) if v23 else None, "|", sum(1 for e in r["ereignisse"] if e["datum"] >= "2023" and e["art"] != "Auflösungsgesetz"), "|", sum(1 for w in r["wahlen"] if w >= "2023"))
rg = sum(1 for r in R for x in r["regierungen"] if x[11:].startswith("Regierung ") and "keine" not in x[11:25]); ro = sum(1 for r in R for x in r["regierungen"] if "Rotation vereinbart" in x)
print(f"\nRegierungen {rg}, Rotation vereinbart {ro}")

# Proteste, Dauer und Anlass
import datetime as _dt, re as _re
D = _dt.date.fromisoformat
ges = []; kz = []; offen = {}
for r in R:
    offen = {}
    for x in r.get("proteste", []):
        d, txt = x[:10], x[11:]
        m = _re.match(r"Protest (.+?) wegen (\w+) \(Druck", txt)
        if m: offen[("k", m.group(1), m.group(2))] = d; continue
        m = _re.match(r"Protest (.+?) wegen (\w+) endet", txt)
        if m:
            k = ("k", m.group(1), m.group(2))
            if k in offen: kz.append((m.group(1), m.group(2), (D(d) - D(offen.pop(k))).days / 7, d))
            continue
        m = _re.match(r"Protest (.+?) \(Ärger", txt)
        if m: offen[("g", m.group(1))] = d; continue
        m = _re.match(r"Protest (.+?) endet", txt)
        if m and ("g", m.group(1)) in offen: ges.append((m.group(1), (D(d) - D(offen.pop(("g", m.group(1))))).days / 7, d))
print(f"\nProteste wegen eines Beschlusses je Lauf {len(ges) / n:.1f}, Dauer Mitte {st.median([x[1] for x in ges]):.0f} Wochen, längste {max(x[1] for x in ges):.0f}, Wochen zusammen je Lauf {sum(x[1] for x in ges) / n:.0f}")
print("   je Milieu (Zahl, Wochen je Lauf):", {m: (sum(1 for x in ges if x[0] == m), round(sum(x[1] for x in ges if x[0] == m) / n)) for m in sorted({x[0] for x in ges})})
print("   je Zeitraum, Wochen je Lauf:", {z: round(sum(x[1] for x in ges if zr(x[2]) == z) / n) for z in ZR})
print(f"Proteste wegen einer Kennzahl je Lauf {len(kz) / n:.1f}, Dauer Mitte {st.median([x[2] for x in kz]):.0f} Wochen, Wochen zusammen je Lauf {sum(x[2] for x in kz) / n:.0f}")
print("   je Kennzahl:", collections.Counter(x[1] for x in kz).most_common(), " je Milieu:", collections.Counter(x[0] for x in kz).most_common())
print("   je Zeitraum, Wochen je Lauf:", {z: round(sum(x[2] for x in kz if zr(x[3]) == z) / n) for z in ZR})
df = [float(_re.search(r"Defizit (-?[\d.]+)", x).group(1)) for r in R for x in r.get("haushalt", [])]
print(f"Haushalte {len(df)}, mit Defizit über 3 % {sum(1 for v in df if v > 3)}, mit Überschuss {sum(1 for v in df if v < 0)}, Mitte {st.median(df):.1f}")
print("   Defizit über 3 % je Jahr (Läufe):", {j: sum(1 for r in R for x in r.get("haushalt", []) if x[:4] == str(j) and float(_re.search(r"Defizit (-?[\d.]+)", x).group(1)) > 3) for j in range(2015, 2027)})
for r in R[:8]:
    for x in r["regierungen"]:
        if "Rotation vereinbart" in x: print("  ", x[:120])

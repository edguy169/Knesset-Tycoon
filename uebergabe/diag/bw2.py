"""Nachtrag 2 zu v46, Punkt 2. An jeder echten Knessetwahl im Spiel 2019 bis 2022: Gantz und Yesh Atid auf einer Liste oder nicht,
Sitze, zwei größte Listen. Dazu abgelehnte Listen mit Gantz oder Yesh Atid und Grund (listen_zug). Aufruf bw2.py vNNN [vNNN]"""
import json, glob, sys, re, statistics as st, collections
def liste(w): return {m.group(1).strip(): int(m.group(2)) for m in re.finditer(r"\s*([^,]+?) (\d+)(?:,|$)", w.split("Knessetwahl ", 1)[-1])}
def q(x, p): x = sorted(x); return x[min(len(x) - 1, int(p * len(x)))] if x else None
def fmt(x): return f"{st.median(x):.0f} ({q(x,.1)} bis {q(x,.9)})" if x else "keine"
mit, ohne, ya, zwei, nw, kein, laeufe = [], [], [], [], 0, 0, 0; G = collections.Counter(); ohne_wahl = 0
for v in sys.argv[1:]:
    for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json"):
        d = json.load(open(f)); laeufe += 1
        W = [w for w in d["wahl_ergebnisse"] if "2019" <= w[:4] <= "2022"]
        if not W: ohne_wahl += 1
        for w in W:
            L = liste(w); nw += 1
            g = [l for l in L if "Partei Gantz" in l.split("+")]
            if g and "Yesh Atid" in g[0].split("+"): mit.append(L[g[0]])
            elif g: ohne.append(L[g[0]])
            else: kein += 1
            y = [l for l in L if "Yesh Atid" in l.split("+") and "Partei Gantz" not in l.split("+")]
            if y: ya.append(L[y[0]])
            zwei.append(sum(sorted(L.values(), reverse=True)[:2]))
        for t, abg, _ in d.get("listen_zug", []):
            if "2019" <= t[:4] <= "2022":
                for a in abg:
                    if "Partei Gantz" in a[0].split("+") and "Yesh Atid" in a[0].split("+"): G[f"{a[3]} ({a[1]} gegen {a[2]})"] += 1
print(f"Läufe {laeufe}, ohne Wahl 2019 bis 2022 {ohne_wahl}, Wahlen {nw}")
print(f"| Gantz mit Yesh Atid | {len(mit)} | {fmt(mit)} |"); print(f"| Gantz ohne Yesh Atid | {len(ohne)} | {fmt(ohne)} |")
print(f"| keine Liste Gantz | {kein} | |"); print(f"| Yesh Atid ohne Gantz | {len(ya)} | {fmt(ya)} |"); print(f"| zwei größte | {nw} | {fmt(zwei)} |")
print("abgelehnt", dict(G))

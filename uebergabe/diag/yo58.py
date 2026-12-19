# Nachtrag 2 zu v58, b. Yachad und Otzma an jeder Wahl ab 2019 (Sitz auf welcher Liste, tritt an und scheitert, Verzicht, Auflösung,
# Anschluss, nicht da), Haredim und rechter Block je Wahl, aufgelöste Listen klar unter der Hürde. Aufruf yo58.py vA [vB]
import json, glob, sys, re, statistics as st, collections
R = []
for v in sys.argv[1:]: R += [json.load(open(f)) for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json")]
RECHTS = {"Likud", "Jüdisches Heim", "Tkuma", "Otzma", "Yachad", "Partei Bennett", "Zehut", "Kulanu", "Yisrael Beiteinu", "Shas", "UTJ"}
st_ = {p: collections.defaultdict(collections.Counter) for p in ("Yachad", "Otzma")}
har = collections.defaultdict(list); hl = collections.Counter(); hl_wahl = collections.Counter()
for d in R:
    W = [w for w in d.get("wahl_ergebnisse", []) if w[:4] >= "2019"]
    alle = d.get("wahl_ergebnisse", [])
    aw = d.get("anteile_wahl", [])
    for i, w in enumerate(W[:5]):
        t = f"{i + 1}."; dt = w[:10]; k = alle.index(w); vor = alle[k - 1][:10] if k else "2000"
        S = {m.group(1).strip(): int(m.group(2)) for m in re.finditer(r"([^,]+?) (\d+)(?:,|$)", w.split("Knessetwahl ", 1)[-1])}
        har[t].append(sum(v for L, v in S.items() if set(L.split("+")) & {"Shas", "UTJ"}))
        ev = {z[11:].split(" ")[0] if not z[11:].startswith("Partei ") else " ".join(z[11:].split(" ")[:2]): z for z in d.get("schicksal", []) if vor < z[:10] <= dt}
        ax = next((x for x in aw if x[0] >= dt), None); a = dict(ax[1]) if ax else {}
        bl = [(l, ok) for dd, b in d.get("listen_bilanz", []) if ax and dd == ax[0] for l, ok, ne, _ in b]
        for l, ok in bl:
            if ok and "+" in l:
                kopf = [K for K in a if K in l.split("+")]
                for K in kopf: a[l] = a.pop(K)
        for p in st_:
            L = next((K for K in S if p in K.split("+")), None)
            z = ev.get(p)
            if L: k_ = "Sitz mit " + ("+".join(sorted(x for x in L.split("+") if x != p)) or "allein")
            elif z and "verzichtet" in z: k_ = "Verzicht für " + z.split("Zusage von ")[-1]
            elif z and "löst sich auf" in z: k_ = "Auflösung"
            elif z and ("schließt sich" in z or "fusioniert" in z): k_ = "Anschluss"
            elif any(p in K.split("+") and v >= 0.3 for K, v in a.items()): k_ = "tritt an, scheitert (" + next(K for K in a if p in K.split("+")) + ")"
            else: k_ = "nicht da"
            st_[p][t][k_] += 1
    for x in d.get("huerde_liste_log", []) or []:
        hl[x[2]] += 1
        j = next((i for i, w in enumerate(W) if w[:10] > x[0]), None)
        if j is not None and j < 5: hl_wahl[(f"{j + 1}.", x[2])] += 1
def md(a): return st.median(a) if a else "-"
print("Läufe", len(R))
print("| Wahl | Haredim (Mitte) |\n| --- | --- |")
for t in ("1.", "2.", "3.", "4.", "5."):
    if har[t]: print(f"| {t} | {md(har[t])} ({len(har[t])}) |")
for p in st_:
    print(p)
    for t in ("1.", "2.", "3."):
        print("  ", t, dict(st_[p][t].most_common(8)))
print("Listen klar unter der Hürde aufgelöst (393), Anzahl über alle Läufe:", hl.most_common(10))
print("  je Wahl:", sorted(hl_wahl.items())[:20])

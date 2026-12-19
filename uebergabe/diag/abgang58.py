# Folgeauftrag zu v58, Punkt 2 b. Abgänge je Partei und Wahl und Zahl der Listen. Aufruf abgang58.py vA [vB]
import json, glob, sys, re, statistics as st, collections
R = []
for v in sys.argv[1:]: R += [json.load(open(f)) for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json")]
TAGE = ["2015", "1.", "2.", "3.", "4.", "5."]
PARTEIEN = ("Hatnua", "Yachad", "Kulanu", "Zehut", "Otzma", "Tkuma", "Jüdisches Heim", "Partei Bennett", "Meretz", "Awoda", "Yesh Atid", "Yisrael Beiteinu", "Partei Gantz")
art = {p: collections.Counter() for p in PARTEIEN}
knesset = collections.defaultdict(list); antritt = collections.defaultdict(list); ueber1 = collections.defaultdict(list); scheitern = collections.defaultdict(list)
for d in R:
    W = d.get("wahl_ergebnisse", [])
    aw = d.get("anteile_wahl", [])
    for i, w in enumerate(W[:6]):
        dt = w[:10]; t = "2015" if i == 0 else f"{i}."
        S = {m.group(1).strip(): int(m.group(2)) for m in re.finditer(r"([^,]+?) (\d+)(?:,|$)", w.split("Knessetwahl ", 1)[-1])}
        knesset[t].append(len(S))
        vor = W[i - 1][:10] if i else "2000"
        weg = {z[11:].split(" löst sich")[0].split(" verzichtet")[0].split(" schließt sich")[0].split(" fusioniert")[0] for z in d.get("schicksal", []) if vor < z[:10] <= dt and any(k in z for k in ("löst sich auf", "verzichtet", "schließt sich", "fusioniert"))}
        a = next((x[1] for x in aw if x[0] >= dt), None)
        if a is not None:
            a = {L: v for L, v in a.items() if (v >= 0.3 and not (set(L.split("+")) & weg)) or L in S}
            antritt[t].append(len(a)); ueber1[t].append(sum(1 for v in a.values() if v >= 1.0))
            scheitern[t].append(sum(1 for L, v in a.items() if v >= 1.0 and not any(set(L.split("+")) <= set(K.split("+")) or L == K for K in S)))
        for z in d.get("schicksal", []):
            if not (vor < z[:10] <= dt): continue
            for p in PARTEIEN:
                if z[11:].startswith(p + " "):
                    k = "Auflösung" if "löst sich auf" in z else "Verzicht" if "verzichtet" in z else "Anschluss" if ("schließt sich" in z or "fusioniert" in z) else "anderes"
                    art[p][(t, k)] += 1
        if i:
            for p in PARTEIEN:
                L = next((K for K in S if p in K.split("+")), None)
                lv = a or {}
                if L: art[p][(t, "Sitz")] += 1
                elif p not in weg and any(p in K.split("+") for K in lv): art[p][(t, "tritt an, scheitert")] += 1
def md(a): return st.median(a) if a else "-"
print("| Wahl | Listen in der Knesset | antretende Listen | Listen ab 1 % | ab 1 % gescheitert |")
print("| --- | --- | --- | --- | --- |")
for t in TAGE:
    if knesset[t]: print(f"| {t} | {md(knesset[t])} | {md(antritt[t])} | {md(ueber1[t])} | {md(scheitern[t])} |")
print()
print("Abgänge je Partei an der 1. bis 3. Wahl ab 2019 (Zahl der Läufe, %d Läufe)" % len(R))
for p in PARTEIEN:
    print(p, " | ".join(f"{t}: " + ", ".join(f"{k} {art[p][(t, k)]}" for k in ("Sitz", "tritt an, scheitert", "Verzicht", "Auflösung", "Anschluss") if art[p][(t, k)]) for t in ("1.", "2.", "3.")))
